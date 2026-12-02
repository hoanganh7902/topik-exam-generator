import { Page } from '@playwright/test';
import { BasePage } from './BasePage';

const BASE_URL_LOGIN = process.env.BASE_URL_LOGIN;

export class LoginPage extends BasePage {
  constructor(page: Page) {
    super(page);
  }

  async goto() {
    await this.page.goto(`${BASE_URL_LOGIN}/login`);
    await this.page.waitForLoadState('networkidle');
  }

  async login(identifier: string, password: string) {
    await this.page.locator('input[name="identifier"]').fill(identifier);
    await this.page.locator('input[name="password"]').fill(password);
    await this.page.locator('button[type="submit"]:has-text("Đăng nhập")').click();
    await this.page.waitForLoadState('networkidle');
    // Verify login actually succeeded by checking URL left /login
    await this.page.waitForURL(url => !url.toString().includes('/login'), { timeout: 15_000 });
    await this.page.waitForTimeout(1000);
    console.log('✓ Đăng nhập thành công');
  }
}
