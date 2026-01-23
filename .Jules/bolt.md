## 2024-05-22 - Misleading File Extensions
**Learning:** Found an image `assets/roti_curry.jpg` that was actually a WebP file. This masked the fact that it was already optimized (format-wise) but could lead to confusion or incorrect MIME type serving.
**Action:** Always verify file contents (magic numbers) or use tools like Pillow to check real formats, not just extensions.
