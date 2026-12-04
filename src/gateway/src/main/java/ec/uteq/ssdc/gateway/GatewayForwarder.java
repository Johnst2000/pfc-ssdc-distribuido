package ec.uteq.ssdc.gateway;

import java.net.URI;
import java.time.Duration;
import java.util.Enumeration;
import java.util.Set;
import java.util.UUID;

import io.github.resilience4j.circuitbreaker.CallNotPermittedException;
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.circuitbreaker.CircuitBreakerRegistry;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.ResponseEntity;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;
import org.springframework.web.util.UriComponentsBuilder;

@Component
public class GatewayForwarder {
    private static final long SAFETY_MARGIN_MILLIS = 75;
    private static final Set<String> HOP_BY_HOP = Set.of(
            "connection", "keep-alive", "proxy-authenticate", "proxy-authorization",
            "te", "trailers", "transfer-encoding", "upgrade", "host", "content-length");

    private final GatewayProperties properties;
    private final CircuitBreakerRegistry breakers;

    public GatewayForwarder(GatewayProperties properties, CircuitBreakerRegistry breakers) {
        this.properties = properties;
        this.breakers = breakers;
    }

    public ResponseEntity<byte[]> forward(
            GatewayRoute route, HttpServletRequest request, byte[] body, AuthenticatedUser user) {
        String baseUrl = properties.getServices().get(route.service());
        if (baseUrl == null || baseUrl.isBlank()) {
            throw unavailable("No hay una URL configurada para el servicio " + route.service(), 1);
        }
        HttpMethod method = HttpMethod.valueOf(request.getMethod());
        URI target = UriComponentsBuilder.fromUriString(baseUrl)
                .path(request.getRequestURI())
                .query(request.getQueryString())
                .build(true)
                .toUri();
        CircuitBreaker breaker = breakers.circuitBreaker(route.service());
        try {
            return breaker.executeCallable(() -> sendWithDeadline(method, target, request, body, user));
        } catch (CallNotPermittedException exception) {
            throw unavailable("El circuito del servicio " + route.service() + " está abierto.",
                    properties.getCircuitBreakerOpenSeconds());
        } catch (DownstreamUnavailableException exception) {
            throw unavailable("El servicio " + route.service() + " no responde. Intente de nuevo en unos segundos.", 1);
        } catch (Exception exception) {
            throw unavailable("No se pudo completar la solicitud al servicio " + route.service() + ".", 1);
        }
    }

    private ResponseEntity<byte[]> sendWithDeadline(
            HttpMethod method, URI target, HttpServletRequest request, byte[] body, AuthenticatedUser user) {
        long budgetMillis = Math.max(1, properties.getTimeoutSeconds() * 1_000L - SAFETY_MARGIN_MILLIS);
        long deadline = System.nanoTime() + Duration.ofMillis(budgetMillis).toNanos();
        int attempts = method == HttpMethod.GET ? 3 : 1;
        Exception lastFailure = null;

        for (int attempt = 1; attempt <= attempts; attempt++) {
            long remainingMillis = Duration.ofNanos(deadline - System.nanoTime()).toMillis();
            if (remainingMillis <= 0) {
                break;
            }
            try {
                ResponseEntity<byte[]> response = sendOnce(method, target, request, body, user, remainingMillis);
                if (!response.getStatusCode().is5xxServerError()) {
                    return response;
                }
                lastFailure = new DownstreamUnavailableException("El servicio respondió con " + response.getStatusCode());
            } catch (RestClientException exception) {
                lastFailure = exception;
            }

            if (attempt == attempts || method != HttpMethod.GET ||
                    Duration.ofNanos(deadline - System.nanoTime()).toMillis() <= 250) {
                break;
            }
            try {
                Thread.sleep(200);
            } catch (InterruptedException exception) {
                Thread.currentThread().interrupt();
                throw new DownstreamUnavailableException("Se interrumpió la llamada al servicio destino.", exception);
            }
        }
        throw new DownstreamUnavailableException("Se agotó el plazo total de la llamada al servicio destino.", lastFailure);
    }

    private ResponseEntity<byte[]> sendOnce(
            HttpMethod method, URI target, HttpServletRequest request, byte[] body,
            AuthenticatedUser user, long remainingMillis) {
        int connectTimeout = (int) Math.max(1, Math.min(500, remainingMillis / 4));
        int readTimeout = (int) Math.max(1, remainingMillis - connectTimeout - 25);
        SimpleClientHttpRequestFactory requestFactory = new SimpleClientHttpRequestFactory();
        requestFactory.setConnectTimeout(Duration.ofMillis(connectTimeout));
        requestFactory.setReadTimeout(Duration.ofMillis(readTimeout));
        RestClient client = RestClient.builder().requestFactory(requestFactory).build();

        RestClient.RequestBodySpec outgoing = client.method(method).uri(target);
        outgoing.headers(headers -> copyRequestHeaders(request, user, headers));
        if (body != null && body.length > 0) {
            outgoing.body(body);
        }
        return outgoing.exchange((clientRequest, clientResponse) -> {
                    byte[] responseBody = clientResponse.getBody().readAllBytes();
                    HttpHeaders responseHeaders = new HttpHeaders();
                    clientResponse.getHeaders().forEach((name, values) -> {
                        if (!HOP_BY_HOP.contains(name.toLowerCase())) {
                            responseHeaders.put(name, values);
                        }
                    });
                    return new ResponseEntity<>(responseBody, responseHeaders, clientResponse.getStatusCode());
                });
    }

    private void copyRequestHeaders(HttpServletRequest request, AuthenticatedUser user, HttpHeaders target) {
        Enumeration<String> names = request.getHeaderNames();
        while (names != null && names.hasMoreElements()) {
            String name = names.nextElement();
            String lower = name.toLowerCase();
            if (HOP_BY_HOP.contains(lower) || lower.startsWith("x-usuario-")) {
                continue;
            }
            Enumeration<String> values = request.getHeaders(name);
            while (values.hasMoreElements()) {
                target.add(name, values.nextElement());
            }
        }
        String requestId = request.getHeader("X-Request-Id");
        target.set("X-Request-Id", requestId == null || requestId.isBlank() ? UUID.randomUUID().toString() : requestId);
        if (user != null) {
            target.set("X-Usuario-Id", user.id());
            target.set("X-Usuario-Rol", user.role());
        }
    }

    private GatewayFailure unavailable(String detail, long retryAfter) {
        return new GatewayFailure(org.springframework.http.HttpStatus.SERVICE_UNAVAILABLE,
                "servicio-no-disponible", "Servicio no disponible", detail, retryAfter);
    }
}
