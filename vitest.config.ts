import { defineConfig } from 'vitest/config';

// Keep the Playwright *.spec.ts suite out of unit-test discovery.
export default defineConfig({
  test: { include: ['tests/**/*.test.ts'], exclude: ['node_modules/**','dist/**'] },
});
