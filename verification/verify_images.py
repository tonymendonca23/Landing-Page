from playwright.sync_api import sync_playwright

def verify_images():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("http://localhost:8080")

        # Verify hero image is webp and visible
        hero = page.locator(".home-img img")
        src = hero.get_attribute("src")
        print(f"Hero src: {src}")
        if "webp" not in src:
            print("Error: Hero image is not webp")

        # Check visible dimensions in browser
        bbox = hero.bounding_box()
        print(f"Hero rendered size: {bbox['width']}x{bbox['height']}")

        # Scroll down to load lazy images
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1000) # wait for load

        # Take screenshot
        page.screenshot(path="verification/verification.png", full_page=True)
        print("Screenshot saved to verification/verification.png")

        browser.close()

if __name__ == "__main__":
    verify_images()
