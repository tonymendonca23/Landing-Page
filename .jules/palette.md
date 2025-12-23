## 2025-12-23 - Semantic Button Migration
**Learning:** Using 'div' for buttons is a pervasive accessibility anti-pattern. Switching to native 'button' elements provides free keyboard access (Tab/Enter/Space) and screen reader support (role='button').
**Action:** Always verify interactive elements are native semantic elements (button, a, input) or have correct ARIA roles and tabindex. Explicitly reset styles (font, border, background) when refactoring legacy 'div' buttons to preserve design fidelity.
