package ec.uteq.ssdc.gateway;

import java.time.Duration;

import io.github.resilience4j.circuitbreaker.CircuitBreakerConfig;
import io.github.resilience4j.circuitbreaker.CircuitBreakerRegistry;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class ResilienceConfiguration {
    @Bean
    CircuitBreakerRegistry circuitBreakerRegistry(GatewayProperties properties) {
        CircuitBreakerConfig config = CircuitBreakerConfig.custom()
                .slidingWindowType(CircuitBreakerConfig.SlidingWindowType.TIME_BASED)
                .slidingWindowSize(properties.getCircuitBreakerWindowSeconds())
                .minimumNumberOfCalls(properties.getCircuitBreakerFailures())
                .failureRateThreshold(100)
                .waitDurationInOpenState(Duration.ofSeconds(properties.getCircuitBreakerOpenSeconds()))
                .permittedNumberOfCallsInHalfOpenState(1)
                .recordException(exception -> exception instanceof DownstreamUnavailableException)
                .build();
        return CircuitBreakerRegistry.of(config);
    }
}
