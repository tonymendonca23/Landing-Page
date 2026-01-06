## 2024-05-23 - Semantic Button Refactoring
**Learning:** Legacy button implementations using `div` tags often nest heading elements (e.g., `<h4>`) for styling. When refactoring to semantic `<button>` tags, the `font-weight` must be explicitly set to `700` (bold) and `font-family` to `inherit` to maintain the original visual appearance while improving accessibility.
**Action:** When converting `div` buttons to `button` elements, always verify and explicitly set font properties and remove nested heading tags to ensure visual consistency and correct semantics.
