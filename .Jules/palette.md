## 2024-10-23 - Refactoring Legacy Div Buttons
**Learning:** This codebase uses `div` elements with nested `h4` tags for buttons. Converting them to semantic `<button>` tags requires explicit CSS resets for `font-weight` (often lost when removing `h4`), `font-family` (doesn't inherit by default), `background`, `border`, and `cursor` to match the original design.
**Action:** When refactoring interactive elements here, always inspect computed styles of the original implementation (especially typography) and apply specific CSS resets to the semantic replacement.
