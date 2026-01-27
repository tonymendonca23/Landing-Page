## 2026-01-27 - Semantic Buttons vs Divs
**Learning:** Found critical "buttons" implemented as `div`s with `h4` tags, rendering them inaccessible to keyboard users and screen readers.
**Action:** Always prioritize converting `div` buttons to semantic `<button>` elements over adding ARIA attributes, but remember to explicitly reset CSS properties (font, border, background) as buttons don't inherit them by default.
