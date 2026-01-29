## 2024-05-22 - Semantic Button Refactoring
**Learning:** Encountered `div` elements wrapping `h4` tags acting as buttons. This pattern breaks accessibility (no keyboard focus, no role). Refactoring to `<a>` tags required explicit `font-weight: 700` to match the previous `h4` visual weight.
**Action:** When refactoring legacy "div buttons", always verify if inner headers (h3, h4) are providing weight/size that needs to be moved to the CSS class of the new button/link element.
