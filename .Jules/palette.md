## 2025-02-18 - Semantic Buttons vs Divs
**Learning:** Legacy "buttons" implemented as `div` wrappers around `h4` tags completely break accessibility (0 accessible buttons found by tools) and require manual implementation of basic behaviors like focus and keyboard support.
**Action:** Always refactor `div` buttons to semantic `<button>` elements, ensuring to reset default browser styles (font, border, background) to match the custom design while gaining native keyboard/screen reader support for free.
