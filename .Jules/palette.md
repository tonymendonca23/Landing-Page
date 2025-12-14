## 2024-05-23 - Semantic HTML & Form Resets
**Learning:** Replacing non-semantic `div` buttons with `<button>` requires explicit font inheritance (`font-family: inherit`) and weight re-application because user agent stylesheets reset these for form elements.
**Action:** Always check font properties when converting divs to buttons.

## 2024-05-23 - Smooth Scrolling
**Learning:** `html { scroll-behavior: smooth; }` is a high-impact, low-code UX improvement for single-page sites.
**Action:** Verify browser compatibility if supporting very old browsers, otherwise default to this.
