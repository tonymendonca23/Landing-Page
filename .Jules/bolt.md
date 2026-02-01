## 2024-02-01 - Image Optimization Strategy
**Learning:** The codebase lacks a build system, so large assets (like the 800KB `home_img.png`) were checked in directly.
**Action:** For this repo, manually convert images to WebP, resize to 2x display density, and commit them. Ensure `width`/`height` attributes are present to prevent CLS, and use `fetchpriority="high"` for the LCP image.
