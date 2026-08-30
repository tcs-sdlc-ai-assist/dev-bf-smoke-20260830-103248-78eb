import { expect, test } from '@playwright/test';

function observeConsole(page: import('@playwright/test').Page): string[] {
  const errors: string[] = [];
  page.on('console', (message) => {
    if (message.type() === 'error') errors.push(message.text());
  });
  page.on('pageerror', (error) => errors.push(error.message));
  return errors;
}

test('viewer sends a heartbeat after initialization and receives the LLD acknowledgement', async ({ page }) => {
  const errors = observeConsole(page);
  await page.goto('/');
  const titleLink = page.locator('a[href^="/titles/"]').first();
  const titleHref = await titleLink.getAttribute('href');
  await titleLink.click();
  await page.getByRole('button', { name: 'Initialize playback' }).click();
  await expect(page.getByText('SESSION READY')).toBeVisible();
  await page.getByLabel('Position (seconds)').fill('87');
  const heartbeatResponse = page.waitForResponse((response) => response.url().includes('/api/v1/playback/session/heartbeat') && response.status() === 200);
  await page.getByRole('button', { name: 'Send heartbeat' }).click();
  await heartbeatResponse;
  await expect(page.getByRole('status')).toHaveText('Heartbeat ACK received.');
  await page.waitForTimeout(3_200);
  await page.getByRole('link', { name: 'Return to collection' }).click();
  await page.locator(`a[href="${titleHref}"]`).click();
  await page.getByRole('button', { name: 'Initialize playback' }).click();
  await expect(page.getByText('87 seconds')).toBeVisible();
  expect(errors).toEqual([]);
});
