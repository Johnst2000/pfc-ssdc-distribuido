package ec.uteq.ssdc.convocatorias;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;

import org.junit.jupiter.api.Test;

class PublicadorEventosTest {

    @Test
    void elCuerpoSigueElContrato() {
        String cuerpo = PublicadorEventos.cuerpo("3f1c2e8a-9b0d-4a77-8a5e-2c1d6f0b7e11",
                Instant.parse("2026-12-03T15:04:05.789Z"), 1L, "Convocatoria de ejemplo - Software");
        assertEquals("{\"eventId\":\"3f1c2e8a-9b0d-4a77-8a5e-2c1d6f0b7e11\","
                + "\"tipo\":\"ConvocatoriaPublicada\",\"version\":1,"
                + "\"ocurridoEn\":\"2026-12-03T15:04:05Z\","
                + "\"datos\":{\"convocatoriaId\":1,\"titulo\":\"Convocatoria de ejemplo - Software\"}}", cuerpo);
    }

    @Test
    void escapaComillasYSaltosDeLinea() {
        String cuerpo = PublicadorEventos.cuerpo("x", Instant.EPOCH, 2L, "Dice \"hola\"\nadiós\\");
        assertTrue(cuerpo.contains("\"titulo\":\"Dice \\\"hola\\\"\\nadiós\\\\\""));
    }
}
