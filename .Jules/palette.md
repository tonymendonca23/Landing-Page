## 2024-10-12 - Legacy Div Buttons Refactor
**Learning:** Refactoring legacy `div` buttons (containing `h4` tags) to semantic `<button>` elements requires explicit CSS resets for `font-family: inherit`, `font-weight: 700`, `border`, `background`, and `cursor` to maintain visual parity.
**Action:** Always check computed styles of inner elements (like `h4`) before refactoring to ensure the new button styles match the original appearance.
