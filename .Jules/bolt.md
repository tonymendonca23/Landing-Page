## 2025-01-05 - [Image Optimization Strategy]
**Learning:** For static sites without build tools, commit optimized assets (WebP) directly and delete originals. Explicit 'width'/'height' and 'object-fit: cover' are crucial for CLS prevention when resizing assets.
**Action:** Always resize assets to near-display dimensions and use 'fetchpriority="high"' for LCP images.
