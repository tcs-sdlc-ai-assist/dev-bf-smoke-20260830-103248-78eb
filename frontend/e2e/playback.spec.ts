import { expect, test } from '@playwright/test';

function observeConsole(page: import('@playwright/test').Page): string[] {
  const errors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') errors.push(message.text());
  });
  page.on('pageerror', (error) => errors.push(error.message));
  return errors;
}

test('viewer initializes a session from a catalog title and sees server session data', async ({ page }) => {
  const errors = observeConsole(page);
  await page.goto('/');
  const titleLink = page.locator('a[href^="/titles/"]').first();
  await titleLink.click();
  const initializeButton = page.getByRole('button', { name: 'Initialize playback' });
  await expect(initializeButton).toBeVisible();
  const initializeResponse = page.waitForResponse((response) => response.url().includes('/api/v1/playback/session/initialize') && response.status() === 200);
  await initializeButton.click();
  await initializeResponse;
  await expect(page.getByText('SESSION READY')).toBeVisible();
  await expect(page.getByText('Resume time')).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Send a progress update' })).toBeVisible();
  expect(errors).toEqual([]);
});
