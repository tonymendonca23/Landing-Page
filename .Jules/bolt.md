## 2026-02-02 - Image Optimization & Aspect Ratios
**Learning:** Bulk resizing images to match CSS dimensions (e.g., 480x400) can distort aspect ratios if the source is different (e.g., square).
**Action:** Always pair fixed-dimension image optimization with `object-fit: cover` in CSS to ensure visual correctness without distortion.
