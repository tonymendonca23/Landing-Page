## 2024-10-25 - Legacy Button Refactoring
**Learning:** The app uses `div > h4` for buttons. Converting to `<button>` requires explicit `font-family: inherit` and `font-weight: 700` to match the previous `h4` style, as user agent styles override these.
**Action:** When refactoring buttons, always inspect the inner typography and apply it to the new button element.
