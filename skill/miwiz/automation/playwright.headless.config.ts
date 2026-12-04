import { defineConfig } from '@playwright/test';
import base from './playwright.config';

/** Cấu hình chạy không giao diện (sandbox/CI): playwright test --config=playwright.headless.config.ts */
export default defineConfig({
  ...base,
  fullyParallel: false,
  workers: 1,
  reporter: [['line']],
  use: { ...base.use, headless: true, trace: 'off', video: 'off' },
});
