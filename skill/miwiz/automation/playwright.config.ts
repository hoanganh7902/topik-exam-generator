import { defineConfig, devices } from '@playwright/test';
import 'dotenv/config';

/**
 * Playwright Configuration
 * Xem thêm: https://playwright.dev/docs/test-configuration
 */
export default defineConfig({
  // Thư mục chứa các file test
  testDir: './tests',

  // Chạy tất cả test trong mỗi file song song
  fullyParallel: true,

  // Không cho phép test.only khi chạy trên CI
  forbidOnly: !!process.env.CI,

  // Số lần retry khi test thất bại (chỉ trên CI)
  retries: process.env.CI ? 2 : 0,

  // Số worker chạy song song (chỉ trên CI dùng 1)
  workers: process.env.CI ? 1 : undefined,

  // Thư mục lưu artifacts (screenshots, videos, traces) khi test chạy
  outputDir: './outputs/test-results',

  // Reporter để xuất kết quả
  reporter: [
    ['html', { outputFolder: './outputs/playwright-report', open: 'never' }],
    ['json', { outputFile: './outputs/results.json' }],
    ['junit', { outputFile: './outputs/results.xml' }],
    ['list'],
  ],

  // Cấu hình chung cho tất cả test
  use: {
    // Base URL để dùng với page.goto('/')
    // baseURL: 'http://localhost:3000',
    headless: false,

    // Thu thập trace khi retry lần đầu
    trace: 'on-first-retry',

    // Chụp screenshot khi test thất bại
    screenshot: 'only-on-failure',

    // Ghi video khi test thất bại
    video: 'retain-on-failure',
  },

  // Các project / browser cần test
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
    },

    // Test trên mobile
    // {
    //   name: 'Mobile Chrome',
    //   use: { ...devices['Pixel 5'] },
    // },
    // {
    //   name: 'Mobile Safari',
    //   use: { ...devices['iPhone 12'] },
    // },
  ],

  // Khởi động web server trước khi chạy test (nếu cần)
  // webServer: {
  //   command: 'npm run start',
  //   url: 'http://localhost:3000',
  //   reuseExistingServer: !process.env.CI,
  // },
});
