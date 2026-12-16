import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig } from 'vitest/config';
import generatedTestPatterns from '../scripts/generated-test-patterns.json';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

export default defineConfig({
  resolve: {
    alias: [
      { find: /^openai$/, replacement: path.resolve(root, 'src/index.ts') },
      { find: /^openai\/(.*)$/, replacement: path.resolve(root, 'src/$1') },
    ],
  },
  test: {
    environment: 'node',
    globals: true,
    testTimeout: 30_000,
    include: ['tests/**/*.test.ts'],
    exclude: [
      ...generatedTestPatterns.map((pattern) => (pattern.endsWith('.test.ts') ? pattern : `${pattern}/**`)),
      'tests/live/**',
    ],
    fileParallelism: true,
    maxWorkers: 4,
  },
});
