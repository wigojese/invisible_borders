import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { dailyAverage } from './server/dailyAverage.ts';

export default defineConfig({
  plugins: [react(), dailyAverage()],
  build: { target: 'es2022', sourcemap: true },
  server: { port: 5173, strictPort: true, fs: {deny:['.env','.env.*','*.{crt,pem}','**/.git/**','**/.local/**']} },
});
