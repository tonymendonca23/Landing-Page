## 2024-05-22 - Semantic Button Refactor
**Learning:** Legacy components often use `div` elements with nested headings (e.g., `<h4>`) to mimic buttons. This breaks accessibility (no role, no keyboard support) and semantics.
**Action:** When refactoring to `<button>`, remove the nested heading and apply explicit `font-weight: 700` (or matching weight) and `font-family: inherit` to the button class to maintain visual consistency while restoring native accessibility features.
