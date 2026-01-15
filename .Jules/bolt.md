## 2026-01-15 - Misleading Asset Extensions
**Learning:** Found `.jpg` files that were actually WebP binaries (e.g., `roti_curry.jpg`). This can mislead optimization tools or manual checks.
**Action:** Always verify file signatures (e.g., using `file` command or PIL) before processing assets, rather than relying on extensions.
