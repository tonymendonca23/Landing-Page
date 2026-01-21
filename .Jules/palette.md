## 2026-01-21 - Accessibility Refactor and CSS Fixes
**Learning:** Legacy `div` buttons with `h4` tags prevent keyboard accessibility and screen reader support. Refactoring them to `<button>` requires explicit CSS resets for font inheritance and focus states to maintain visual parity while enabling accessibility.
**Action:** When auditing legacy code, always check "buttons" implemented as `div`s and refactor to semantic HTML, ensuring all interactive elements have visible focus indicators (`outline`) especially on varying background colors.
