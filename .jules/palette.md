## 2024-05-23 - Semantic Buttons vs Divs
**Learning:** Replacing `div` buttons with `button` tags requires explicit CSS resets (font-family, border, padding) because user agent stylesheets apply default styles to `<button>`. However, the accessibility win (keyboard focus, screen reader roles) is instant and massive.
**Action:** Always check `div.btn` or similar patterns and refactor to `<button>` immediately, ensuring CSS matches the original look.
