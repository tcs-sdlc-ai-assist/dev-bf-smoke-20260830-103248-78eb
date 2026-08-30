import { defineConfig, devices } from '@playwright/test';

/** Configure deterministic browser journeys against the live Vite application. */
export default defineConfig({
  testDir: './e2e',
  timeout: 45_000,
  workers: 1,
  reporter: [['list'], ['json', { outputFile: 'e2e-results.json' }]],
  use: {
    baseURL: process.env.PLAYWRIGHT_BASE_URL ?? 'http://127.0.0.1:5173',
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },
  webServer: [
    {
      command: 'cd ../backend && rm -f /tmp/cloneflix-e2e.db && DATABASE_URL=sqlite+aiosqlite:////tmp/cloneflix-e2e.db SESSION_TTL_SECONDS=3 PYTHONPATH=. "$HOME/venvs/cloneflix/bin/python" -m uvicorn app.main:app --host 127.0.0.1 --port 8000',
      url: 'http://127.0.0.1:8000/api/health',
      reuseExistingServer: true,
      timeout: 30_000,
    },
    {
      command: 'VITE_PROXY_TARGET=http://127.0.0.1:8000 VITE_DEMO_ACCESS_TOKEN=lantern-demo-token VITE_DEMO_ADULT_PROFILE_ID=22222222-2222-2222-2222-222222222222 node node_modules/vite/bin/vite.js --host 127.0.0.1 --port 5173',
      url: 'http://127.0.0.1:5173',
      reuseExistingServer: true,
      timeout: 30_000,
    },
  ],
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
});
