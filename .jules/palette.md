# Palette's Journal

## 2024-05-22 - Semantic Buttons
**Learning:** Legacy code often uses `div`s for buttons, which breaks keyboard accessibility and screen reader support. Converting these to semantic `<button>` elements requires careful CSS handling (resetting borders, fonts, padding) to maintain the original design.
**Action:** When refactoring `div` buttons, always explicitly set `font-family`, `border`, and `cursor` in CSS, as user agent stylesheets will override these for `<button>` elements.
