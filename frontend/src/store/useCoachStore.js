import { create } from 'zustand'
export const useCoachStore = create((set) => ({
  messages: [], facts: null, plan: null, simulation: null,
  addMessage: (m) => set((s) => ({ messages: [...s.messages, m] })),
  setFacts: (facts) => set({ facts }),
  setPlan: (plan) => set({ plan }),
  setSimulation: (simulation) => set({ simulation }),
}))
