## 2024-10-26 - Semantic HTML for Interactive Elements
**Learning:** Using `div`s for buttons creates significant accessibility barriers (no keyboard focus, no screen reader role).
**Action:** Always use `button` or `a` tags for interactive elements. If converting legacy code, ensure to reset default user agent styles (border, background, font) and add explicit focus indicators.
