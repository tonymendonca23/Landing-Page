## 2024-05-22 - Static Asset Management
**Learning:** This project lacks a build system, which results in raw, unoptimized images (PNG/JPG) being committed directly to the repository. This causes unnecessary bloat and slower page loads.
**Action:** When working on assets in this repo, manually optimize images to WebP format using scripts (e.g., Pillow) and ensure HTML elements have explicit `width`, `height`, and `loading` attributes before committing.
