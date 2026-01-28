## 2025-01-28 - Misleading File Extensions
**Learning:** discovered `assets/roti_curry.jpg` was actually a WebP file disguised with a .jpg extension. Trusting extensions blindly can lead to processing errors or skipped optimizations.
**Action:** Always verify image formats programmatically (e.g. using `PIL.Image.open()` or `file` command) rather than relying on filenames.
