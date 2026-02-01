## 2026-02-01 - Semantic Button Refactoring
**Learning:** Replacing non-semantic `div` buttons (wrapping `h4`) with `<a>` tags requires explicitly restoring `font-weight: 700` and `font-family: inherit` to match the removed heading's browser defaults.
**Action:** When refactoring legacy buttons, always inspect the computed styles of the inner elements (like `h4`) and apply them to the new container class.
