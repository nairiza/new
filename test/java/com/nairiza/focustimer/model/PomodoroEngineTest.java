package com.nairiza.focustimer.model;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class PomodoroEngineTest {

    @Test
    void constructorRechazaValoresFueraDeRango() {
        assertThrows(IllegalArgumentException.class, () -> new PomodoroEngine(0, 5));
        assertThrows(IllegalArgumentException.class, () -> new PomodoroEngine(-10, 5));
        assertThrows(IllegalArgumentException.class, () -> new PomodoroEngine(25, 0));
        assertThrows(IllegalArgumentException.class, () -> new PomodoroEngine(181, 5));
    }

    @Test
    void estadoInicialEsIdleConTiempoFormateado() {
        PomodoroEngine engine = new PomodoroEngine();

        assertEquals(TimerState.IDLE, engine.getState());
        assertEquals("25:00", engine.getFormattedTime());
        assertEquals(0.0, engine.getProgress());
        assertFalse(engine.tick(), "tick() no debe avanzar en IDLE");
        assertEquals(25 * 60, engine.getRemainingSeconds());
    }

    @Test
    void transicionCompletaDeEnfoqueADescansoYDeVuelta() {
        PomodoroEngine engine = new PomodoroEngine(1, 1);
        assertTrue(engine.start());
        assertEquals(TimerState.FOCUS, engine.getState());

        // 59 ticks no cambian de fase todavia
        for (int i = 0; i < 59; i++) {
            assertFalse(engine.tick());
        }
        assertEquals("00:01", engine.getFormattedTime());

        // El tick 60 completa el enfoque y pasa a descanso
        assertTrue(engine.tick());
        assertEquals(TimerState.BREAK, engine.getState());
        assertEquals(1, engine.getCompletedFocusSessions());
        assertEquals("01:00", engine.getFormattedTime());

        // Completar el descanso regresa a enfoque
        for (int i = 0; i < 59; i++) {
            assertFalse(engine.tick());
        }
        assertTrue(engine.tick());
        assertEquals(TimerState.FOCUS, engine.getState());
    }

    @Test
    void pausaYReanudacionRecuerdanLaFaseAnterior() {
        PomodoroEngine engine = new PomodoroEngine(1, 1);
        engine.start();

        // Avanzar hasta BREAK
        for (int i = 0; i < 60; i++) {
            engine.tick();
        }
        assertEquals(TimerState.BREAK, engine.getState());

        assertTrue(engine.pause());
        assertEquals(TimerState.PAUSED, engine.getState());
        assertFalse(engine.tick(), "tick() no debe avanzar en PAUSED");

        assertTrue(engine.resume());
        assertEquals(TimerState.BREAK, engine.getState());
    }

    @Test
    void resetRestauraEstadoIdleSinPerderSesionesCompletadas() {
        PomodoroEngine engine = new PomodoroEngine(1, 1);
        engine.start();
        for (int i = 0; i < 60; i++) {
            engine.tick();
        }

        engine.reset();

        assertEquals(TimerState.IDLE, engine.getState());
        assertEquals("01:00", engine.getFormattedTime());
        assertEquals(1, engine.getCompletedFocusSessions());
    }
}