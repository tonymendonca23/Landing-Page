## 2025-01-20 - [WebP Asset Mislabeling]
**Learning:** Found an image file (`roti_curry.jpg`) that was actually a WebP file (1536x1097) but labeled as `.jpg`. This indicates that assets might have been manually renamed without conversion.
**Action:** Always verify image format programmatically (e.g. using PIL or `file` command) before attempting optimization, rather than relying on file extensions.
