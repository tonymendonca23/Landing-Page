## 2024-05-23 - Non-semantic Button Pattern
**Learning:** The codebase used `div` wrappers containing `h4` elements to simulate buttons (`.btn`, `.sign-up-btn`), which completely breaks accessibility (no focus, no role).
**Action:** Always verify the underlying HTML tag of interactive elements. Refactoring to semantic `<button>` tags is a high-priority fix that enables keyboard navigation and screen reader support immediately.
