## 2024-01-06 - Image Optimization Strategy
**Learning:** In static sites without build systems, replacing heavy PNG/JPG assets with optimized WebP versions and deleting the originals is necessary to prevent repo bloat, but requires careful verification of all references.
**Action:** Always script the discovery of dimensions and updating of HTML references to ensure no broken links or CLS issues from missing width/height.
