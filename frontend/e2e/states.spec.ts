import { expect, test } from '@playwright/test';

function observeConsole(page: import('@playwright/test').Page): string[] {
  const errors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') errors.push(message.text());
  });
  page.on('pageerror', (error) => errors.push(error.message));
  return errors;
}

test('catalog exposes loading and empty states with controlled API responses', async ({ page }) => {
  const errors = observeConsole(page);
  await page.route('**/api/v1/catalog/titles?limit=12&offset=0', async (route) => {
    await new Promise((resolve) => setTimeout(resolve, 250));
    await route.fulfill({ contentType: 'application/json', body: JSON.stringify({ items: [], total: 0 }) });
  });
  await page.goto('/');
  await expect(page.getByText('Opening the archive')).toBeVisible();
  await expect(page.getByText('The collection is taking a breath.')).toBeVisible();
  await expect(page.locator('a[href^="/titles/"]')).toHaveCount(0);
  expect(errors).toEqual([]);
});

test('viewer receives an unauthorized playback rejection through the UI', async ({ page }) => {
  const errors = observeConsole(page);
  await page.goto('/');
  await page.locator('a[href^="/titles/"]').first().click();
  await page.route('**/api/v1/playback/session/initialize', async (route) => {
    await route.fulfill({ status: 401, contentType: 'application/json', body: JSON.stringify({ detail: 'Invalid or missing bearer token.' }) });
  });
  await page.getByRole('button', { name: 'Initialize playback' }).click();
  await expect(page.getByRole('alert')).toHaveText('Invalid or missing bearer token.');
  expect(errors.filter((error) => !error.includes('status of 401'))).toEqual([]);
});
