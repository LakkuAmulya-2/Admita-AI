import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        background: "rgb(var(--background) / <alpha-value>)",
        foreground: "rgb(var(--foreground) / <alpha-value>)",
        card: "rgb(var(--card) / <alpha-value>)",
        primary: {
          DEFAULT: "#6366f1",
          foreground: "#ffffff",
          50: "#eef2ff",
          100: "#e0e7ff",
          500: "#6366f1",
          600: "#4f46e5",
          700: "#4338ca",
        },
        accent: {
          DEFAULT: "#06b6d4",
          violet: "#8b5cf6",
          pink: "#ec4899",
        },
        muted: "#64748b",
      },
      boxShadow: {
        soft: "0 20px 45px rgba(15, 23, 42, 0.06)",
        glow: "0 0 60px rgba(99, 102, 241, 0.25)",
        "glow-cyan": "0 0 40px rgba(6, 182, 212, 0.3)",
        card: "0 4px 24px rgba(99, 102, 241, 0.08), 0 1px 3px rgba(0,0,0,0.04)",
      },
      backgroundImage: {
        "gradient-radial": "radial-gradient(var(--tw-gradient-stops))",
        "hero-mesh":
          "radial-gradient(at 40% 20%, rgba(99,102,241,0.3) 0px, transparent 50%), radial-gradient(at 80% 0%, rgba(6,182,212,0.2) 0px, transparent 50%), radial-gradient(at 0% 50%, rgba(236,72,153,0.15) 0px, transparent 50%)",
      },
      animation: {
        float: "float 6s ease-in-out infinite",
        shimmer: "shimmer 2s linear infinite",
      },
      keyframes: {
        float: {
          "0%, 100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-10px)" },
        },
        shimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" },
        },
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
