## 2024-05-23 - Misleading File Extensions
**Learning:** `roti_curry.jpg` was actually a WebP file (RIFF header) with a `.jpg` extension.
**Action:** Always verify file types with `file` command or `Pillow` before processing, rather than relying on extensions.
