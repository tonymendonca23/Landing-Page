## 2024-05-22 - Semantic Button Refactoring
**Learning:** Replacing `div` buttons with semantic `<button>` elements requires explicit CSS resets for `font-family` (to inherit) and `font-weight` (to match design), as well as adding `:focus-visible` styles which are native to buttons but need customization to match the design system.
**Action:** When refactoring legacy components, always check computed styles before and after to ensure visual regression is avoided, and explicitly verify keyboard focusability.
