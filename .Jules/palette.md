## 2026-01-18 - Semantic Button Refactoring
**Learning:** Refactoring legacy `div` buttons (containing `h4` tags) to semantic `<button>` elements requires explicit CSS resets for `font-family: inherit`, `font-weight: 700`, `border`, `background`, and `cursor` to maintain visual parity.
**Action:** Always inspect computed styles of the original element before refactoring to semantic HTML to ensure no visual regressions.
