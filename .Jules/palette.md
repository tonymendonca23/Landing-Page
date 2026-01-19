## 2026-01-19 - Semantic Button Refactoring
**Learning:** Refactoring legacy `div` buttons (containing `h4` tags) to semantic `<button>` elements breaks visual parity because `<button>` does not inherit font properties by default and `h4` provides implicit bolding.
**Action:** When replacing `div > h4` buttons with `<button>`, explicitly set `font-family: inherit` and `font-weight: 700` (or appropriate weight) on the button class to maintain the original design.
