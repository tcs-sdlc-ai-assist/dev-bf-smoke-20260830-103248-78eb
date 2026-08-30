import { expect, test } from '@playwright/test';

/** Capture browser errors so a visually rendered page cannot hide runtime failures. */
function observeConsole(page: import('@playwright/test').Page): string[] {
  const errors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') errors.push(message.text());
  });
  page.on('pageerror', (error) => errors.push(error.message));
  return errors;
}

test('catalog loads published backend titles and opens a title through its link', async ({ page }) => {
  const errors = observeConsole(page);
  const catalogResponse = page.waitForResponse((response) => response.url().includes('/api/v1/catalog/titles') && response.status() === 200);
  await page.goto('/');
  await catalogResponse;
  const titleLink = page.locator('a[href^="/titles/"]').first();
  await expect(titleLink).toBeVisible();
  const titleName = await titleLink.getByRole('heading').innerText();
  await titleLink.click();
  await expect(page.locator('h1')).toHaveText(titleName);
  await expect(page.getByRole('button', { name: 'Initialize playback' })).toBeVisible();
  await page.screenshot({ path: 'e2e-artifacts/playback-desktop.png', fullPage: true });
  expect(errors).toEqual([]);
});

test('catalog remains usable on a mobile viewport', async ({ page }) => {
  const errors = observeConsole(page);
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  await expect(page.locator('a[href^="/titles/"]').first()).toBeVisible();
  await page.screenshot({ path: 'e2e-artifacts/catalog-mobile.png', fullPage: true });
  expect(errors).toEqual([]);
});
