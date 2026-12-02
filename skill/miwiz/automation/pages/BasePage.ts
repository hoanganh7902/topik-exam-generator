import { Page, Locator } from '@playwright/test';

/**
 * Base Page Object - lớp cha cho tất cả Page Objects
 * Sử dụng Page Object Model (POM) để tái sử dụng code
 */
export class BasePage {
  readonly page: Page;

  constructor(page: Page) {
    this.page = page;
  }

  async navigate(path: string = '/') {
    await this.page.goto(path);
  }

  async waitForPageLoad() {
    await this.page.waitForLoadState('networkidle');
  }

  async getTitle(): Promise<string> {
    return await this.page.title();
  }
}
