package ec.uteq.ssdc.plantilla;

import java.util.Map;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

// GET /health segun la seccion 5 del contrato: {"servicio": "<nombre>", "estado": "ok"}
@RestController
public class HealthController {

    private final String servicio;

    public HealthController(@Value("${spring.application.name}") String servicio) {
        this.servicio = servicio;
    }

    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("servicio", servicio, "estado", "ok");
    }
}
