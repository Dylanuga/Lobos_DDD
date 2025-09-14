// Estado global con Zustand (ejemplo: useGameStore)
import { create } from 'zustand';

interface GameState {
  // Definir aquí el estado global del juego
}

export const useGameStore = create<GameState>(() => ({
  // Estado inicial
}));
