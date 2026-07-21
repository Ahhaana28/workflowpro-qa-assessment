"""
PART 1 - Debugging Flaky Test

Flakiness Issues:
1. No explicit waits.
2. URL checked immediately after login.
3. Dynamic dashboard loading.
4. Hardcoded credentials.
5. No error handling.
6. No retry mechanism.
7. 2FA not handled.
8. Different tenant loading times.
9. Browser differences in CI.
10. Browser always closes without cleanup.

Root Causes:
- CI servers are slower.
- Network latency.
- Asynchronous page loading.
- Different browsers and screen sizes.

Suggested Fix:
"""

from playwright.sync_api import sync_playwright

def test_user_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        page.goto("https://app.workflowpro.com/login")

        page.fill("#email", "admin@company1.com")
        page.fill("#password", "password123")

        page.click("#login-btn")

        page.wait_for_url("**/dashboard")
        page.locator(".welcome-message").wait_for()

        assert page.locator(".welcome-message").is_visible()

        browser.close()