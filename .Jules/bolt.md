# BOLT'S JOURNAL

## 2024-01-17 - Optimizing Hero Image
**Learning:** The hero image was a 792KB PNG, which is extremely large for a static site. Converting to WebP reduced it to 92KB (~88% reduction). Adding `width` and `height` attributes prevents CLS. `object-fit: cover` ensures it looks good even if aspect ratio changes.
**Action:** Always check image formats and sizes, especially for LCP elements.
