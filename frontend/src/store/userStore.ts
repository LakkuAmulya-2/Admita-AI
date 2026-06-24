"use client";

import { create } from "zustand";
import { persist } from "zustand/middleware";

interface UserState {
  id?: number;
  email?: string;
  token?: string | null;
  setUser: (u: Partial<UserState>) => void;
  setToken: (token: string | null) => void;
  logout: () => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set) => ({
      id: undefined,
      email: undefined,
      token: null,
      setUser: (u) => set((s) => ({ ...s, ...u })),
      setToken: (token) =>
        set(() => {
          if (typeof window !== "undefined") {
            if (token) window.localStorage.setItem("admita:token", token);
            else window.localStorage.removeItem("admita:token");
          }
          return { token };
        }),
      logout: () =>
        set(() => {
          if (typeof window !== "undefined") {
            window.localStorage.removeItem("admita:token");
          }
          return { id: undefined, email: undefined, token: null };
        }),
    }),
    { name: "admita-user" }
  )
);
