package ec.uteq.ssdc.gateway;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import java.net.ServerSocket;
import java.time.Duration;

import io.github.resilience4j.circuitbreaker.CircuitBreakerRegistry;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.mock.web.MockHttpServletRequest;

class GatewayForwarderTest {
    @Test
    void unavailableDestinationReturns503WithinThreeSeconds() throws Exception {
        int closedPort;
        try (ServerSocket socket = new ServerSocket(0)) {
            closedPort = socket.getLocalPort();
        }

        GatewayProperties properties = new GatewayProperties();
        properties.getServices().put("identidad", "http://127.0.0.1:" + closedPort);
        GatewayForwarder forwarder = new GatewayForwarder(properties, CircuitBreakerRegistry.ofDefaults());
        GatewayRoute login = new GatewayRoute("identidad", java.util.Set.of(), true);
        MockHttpServletRequest request = new MockHttpServletRequest("POST", "/api/v1/auth/login");

        long started = System.nanoTime();
        assertThatThrownBy(() -> forwarder.forward(login, request, "{}".getBytes(), null))
                .isInstanceOf(GatewayFailure.class)
                .satisfies(error -> assertThat(((GatewayFailure) error).getStatus())
                        .isEqualTo(HttpStatus.SERVICE_UNAVAILABLE));
        Duration elapsed = Duration.ofNanos(System.nanoTime() - started);

        assertThat(elapsed).isLessThan(Duration.ofSeconds(3));
    }
}
