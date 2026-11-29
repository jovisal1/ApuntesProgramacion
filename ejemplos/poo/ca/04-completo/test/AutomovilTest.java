import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class AutomovilTest {
    private Automovil auto;

    @BeforeEach
    void preparar() {
        auto = new Automovil("Seat", "Rojo", 100);
    }

    @Test
    void constructorConservaLosDatos() {
        assertEquals("Seat", auto.getMarca());
        assertEquals("Rojo", auto.getColor());
        assertEquals(100, auto.getPotencia());
        assertEquals(0, auto.getVelocidad());
    }

    @Test
    void constructorSinArgumentosUsaValoresIniciales() {
        Automovil otro = new Automovil();
        assertEquals("Sense especificar", otro.getMarca());
        assertEquals("Blanco", otro.getColor());
        assertEquals(100, otro.getPotencia());
        assertEquals(0, otro.getVelocidad());
    }

    @Test
    void constructorDeDosArgumentosUsaColorBlanco() {
        Automovil otro = new Automovil("Renault", 120);
        assertEquals("Renault", otro.getMarca());
        assertEquals("Blanco", otro.getColor());
        assertEquals(120, otro.getPotencia());
    }

    @Test
    void acelerarAumentaLaVelocidad() {
        assertTrue(auto.acelerar(30));
        assertEquals(30, auto.getVelocidad());
    }

    @Test
    void acelerarAcumulaCambios() {
        auto.acelerar(20);
        auto.acelerar(10);
        assertEquals(30, auto.getVelocidad());
    }

    @Test
    void admiteElLimiteExacto() {
        assertTrue(auto.acelerar(Automovil.VELOCIDAD_MAXIMA));
        assertEquals(200, auto.getVelocidad());
    }

    @Test
    void rechazaExcesoSinCambiarElEstado() {
        auto.acelerar(190);
        assertFalse(auto.acelerar(11));
        assertEquals(190, auto.getVelocidad());
    }

    @Test
    void rechazaIncrementoCero() {
        assertFalse(auto.acelerar(0));
        assertEquals(0, auto.getVelocidad());
    }

    @Test
    void rechazaIncrementoNegativo() {
        assertFalse(auto.acelerar(-5));
        assertEquals(0, auto.getVelocidad());
    }

    @Test
    void frenarReduceLaVelocidad() {
        auto.acelerar(30);
        assertTrue(auto.frenar(10));
        assertEquals(20, auto.getVelocidad());
    }

    @Test
    void frenarNoProduceVelocidadNegativa() {
        auto.acelerar(30);
        assertTrue(auto.frenar(50));
        assertEquals(0, auto.getVelocidad());
    }

    @Test
    void rechazaFrenadoNoPositivo() {
        auto.acelerar(30);
        assertFalse(auto.frenar(0));
        assertFalse(auto.frenar(-10));
        assertEquals(30, auto.getVelocidad());
    }

    @Test
    void puedeCambiarElColor() {
        assertTrue(auto.setColor("Azul"));
        assertEquals("Azul", auto.getColor());
    }

    @Test
    void rechazaColorVacioSinCambiarElAnterior() {
        assertFalse(auto.setColor("   "));
        assertEquals("Rojo", auto.getColor());
    }

    @Test
    void rechazaColorNullSinCambiarElAnterior() {
        assertFalse(auto.setColor(null));
        assertEquals("Rojo", auto.getColor());
    }

    @Test
    void losObjetosTienenEstadoIndependiente() {
        Automovil otro = new Automovil("Renault", 120);
        auto.acelerar(30);
        assertEquals(30, auto.getVelocidad());
        assertEquals(0, otro.getVelocidad());
    }

    @Test
    void unAliasComparteElMismoObjeto() {
        Automovil alias = auto;
        alias.acelerar(10);
        assertEquals(10, auto.getVelocidad());
        assertTrue(alias == auto);
    }

    @Test
    void compruebaPotenciaSinCrearUnObjeto() {
        assertTrue(Automovil.esPotenciaValida(100));
        assertFalse(Automovil.esPotenciaValida(0));
        assertFalse(Automovil.esPotenciaValida(-1));
    }
}
