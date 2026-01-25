## 2025-01-25 - Manual Asset Optimization Pattern
**Learning:** This static site lacks a build step, requiring manual image optimization (WebP conversion, resizing) and committing of binary assets. Explicit `width`/`height` attributes are crucial for CLS prevention in this raw HTML environment.
**Action:** Use Python scripts (Pillow) for batch optimization and Playwright for visual verification before committing optimized assets and removing originals.
