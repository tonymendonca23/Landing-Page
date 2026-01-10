## 2024-05-22 - Semantic Button Refactoring
**Learning:** Legacy button implementations using `div` wrappers often rely on implicit styling (like heading tags) that must be explicitly recreated when moving to semantic `<button>` tags. Specifically, `font-family: inherit` and `font-weight: 700` were needed to match the removed `h4` styles.
**Action:** When refactoring non-semantic interactive elements, always verify computed styles of the original implementation and explicitly set `font-family`, `font-weight`, and `cursor` properties on the new semantic element to ensure visual consistency.
