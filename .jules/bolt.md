## 2024-05-23 - Image Optimization Strategy
**Learning:** Static sites without build pipelines often have unoptimized images (PNG/JPG) with massive dimensions compared to their display size.
**Action:** Use Python/Pillow to resize and convert images to WebP. Always add `width`/`height` to `<img>` to prevent CLS, and use `loading="lazy"` for below-the-fold content.
