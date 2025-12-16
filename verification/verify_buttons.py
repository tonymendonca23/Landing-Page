from playwright.sync_api import sync_playwright, expect

def check_buttons():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:8080")

        # Check "Join Us" button
        join_btn = page.locator(".btn")
        signup_btn = page.locator(".sign-up-btn")

        print(f"Join Us tag: {join_btn.evaluate('el => el.tagName')}")
        print(f"Sign Up tag: {signup_btn.evaluate('el => el.tagName')}")

        # check if they are focusable
        # Reset focus to body
        page.evaluate("document.body.focus()")

        # 3 links in nav: Home, About, Recipes
        # Then Join Us button? No, source order:
        # header -> nav -> links (3)
        # home -> home-content -> btn (Join Us)

        # Press Tab 3 times to pass nav
        for _ in range(3):
            page.keyboard.press("Tab")

        # Next tab should be "Join Us" button
        page.keyboard.press("Tab")
        active_tag_1 = page.evaluate("document.activeElement.tagName")
        active_text_1 = page.evaluate("document.activeElement.textContent")
        print(f"Active element after 4 tabs: {active_tag_1} - {active_text_1.strip()}")

        # Verify focus style (optional, but good for debugging if we could inspect computed styles)

        page.screenshot(path="verification/after_fix.png")
        browser.close()

if __name__ == "__main__":
    check_buttons()
