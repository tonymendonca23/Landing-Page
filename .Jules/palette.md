## 2026-01-25 - Div Buttons Pattern
**Learning:** Found critical accessibility anti-pattern where `div` elements were used as buttons with `h4` tags inside. This completely excludes keyboard and screen reader users.
**Action:** When refactoring legacy code, always check "buttons" for semantic validity. If converting to `<button>`, ensure to reset/match styles (especially font-weight and font-family inheritance) to prevent visual regression.
