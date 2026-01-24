## 2026-01-24 - [Misleading File Extensions & Huge PNGs]
**Learning:** Found a 792KB PNG (`home_img.png`) serving as the LCP element, and a file named `roti_curry.jpg` that was actually a WebP image. Trusting file extensions can lead to optimization blind spots.
**Action:** Always verify image headers/magic bytes (or use tools like `file` or `Pillow`) before optimizing, and standardize on WebP/AVIF where possible to avoid confusion.
