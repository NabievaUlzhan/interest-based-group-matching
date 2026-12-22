import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// The browser sees one origin, so the session cookie works without CORS rules.
export default defineConfig({
  plugins: [react()],
  server: { port: 5173, proxy: { "/api": "http://127.0.0.1:8000" } },
});
