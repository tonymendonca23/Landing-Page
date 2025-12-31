## 2024-05-23 - Replacing Legacy Fake Buttons
**Learning:** Legacy projects often use `div` elements for buttons to avoid browser default styling, but this breaks accessibility. Replacing them with semantic `<button>` tags requires resetting properties like `border`, `background`, `font-family` (often overlooked), and `font-weight` (if the original used nested headings like `<h4>`).
**Action:** When refactoring fake buttons, always explicitly inherit `font-family`, match `font-weight`, and verify `:focus-visible` states to maintain visual parity while gaining accessibility.
