# Palette's Journal


## 2026-01-13 - Semantic Buttons Refactor
**Learning:** Legacy `div` buttons with nested headings (`h4`) rely on browser defaults for bold text. Converting them to semantic `button` tags strips these defaults, requiring manual CSS restoration.
**Action:** When flattening nested button structures, always explicitly re-apply `font-weight: 700` and `font-family: inherit` to the new `button` elements to match the original design.
