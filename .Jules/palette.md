## 2024-05-23 - [Legacy Button Refactoring]
**Learning:** Legacy codebase uses `div` wrappers for buttons with nested `h4` tags for styling. Refactoring to semantic `<button>` tags requires explicit CSS resets (`font-family: inherit`, `padding: 0` for fixed dimensions) and manually adding `font-weight: 700` to mimic the removed `h4`.
**Action:** When refactoring interactive elements here, always check for nested heading tags and carry their weight/size properties to the parent container to avoid visual regression.
