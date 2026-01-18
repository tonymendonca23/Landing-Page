## 2024-05-22 - Manual Image Optimization Required
**Learning:** This project lacks a build system, so large images (like 791KB PNGs) committed to the repo directly impact performance.
**Action:** Always manually optimize images (WebP, resize) and use `object-fit: cover` in CSS to handle aspect ratio mismatches caused by fixed-dimension containers.
