## 2024-05-23 - Fake Buttons Anti-Pattern
**Learning:** This application used `<div>` elements with click handlers (or just empty) as buttons. This completely excludes keyboard users and screen readers.
**Action:** When identifying buttons, always check the underlying tag. If it's a `<div>` or `<span>`, convert it to `<button>` or `<a>` and ensure styles (especially `font-family` and `border`) are preserved or reset.
