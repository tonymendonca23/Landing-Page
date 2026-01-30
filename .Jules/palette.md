## 2026-01-30 - Semantic Button Refactoring
**Learning:** Legacy layouts often wrap headings in divs to create buttons (`<div class="btn"><h4>Text</h4></div>`). Refactoring to `<button>` restores keyboard accessibility but requires explicit CSS updates (font-weight: 700) to match the visual weight previously provided by the heading tag.
**Action:** When converting div-buttons to semantic buttons, always verify computed styles to ensure `font-weight` and `font-size` are preserved, and add explicit `:focus-visible` styles for keyboard users.
