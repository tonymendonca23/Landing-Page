## 2024-01-01 - Image Optimization Strategy
**Learning:** Legacy assets often have incorrect extensions (e.g., WebP labeled as JPG) and massive dimensions relative to their display size (e.g., 1536px for a 144px slot).
**Action:** Always verify image format/size programmatically (e.g., with Pillow) before optimization. Resize images to 2-3x display size (for Retina) and convert to WebP to save >80% bandwidth.
