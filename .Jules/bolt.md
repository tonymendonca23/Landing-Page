## 2026-01-11 - [Image Optimization & Aspect Ratio Management]
**Learning:** Legacy assets often have incorrect file extensions (e.g., WebP labeled as JPG) and inconsistent dimensions. Using Python's `Pillow` for content-based inspection is more reliable than file extensions.
**Action:** Always verify image content type and dimensions programmatically before optimizing. When standardizing dimensions (e.g., square aspect ratio), explicit `object-fit: cover` in CSS is crucial to handle legacy images or slight aspect ratio mismatches without visual distortion.
