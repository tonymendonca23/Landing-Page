## 2025-01-29 - Misleading Image Extensions
**Learning:** Some assets in this codebase have misleading file extensions (e.g., `roti_curry.jpg` was actually a WebP file). This can confuse optimization tools that rely solely on extensions.
**Action:** Always verify image formats programmatically (e.g., using `PIL.Image.open()`) rather than trusting file extensions before processing.
