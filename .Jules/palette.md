## 2026-01-24 - Refactoring Legacy Div Buttons
**Learning:** Legacy `div` buttons often wrap `h4` tags. Converting them to `<button>` requires explicit font inheritance and weight resets (`font-family: inherit`, `font-weight: 700`) to match the original `h4` appearance, alongside standard button resets.
**Action:** When refactoring buttons, always check inner tags (like `h4`) and transfer their typography styles to the new `<button>` element.
