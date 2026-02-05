## 2025-02-05 - Image Optimization and CLS Prevention
**Learning:** Legacy assets (PNGs/JPGs) were significantly oversized (e.g., 792KB home image), and missing `width`/`height` attributes in HTML risked Cumulative Layout Shift (CLS) despite CSS constraints.
**Action:** Default to converting photographic assets to WebP and explicitly setting `width` and `height` attributes in HTML that match the CSS-rendered size (or aspect ratio) to allow the browser to reserve space before images load. Use `fetchpriority="high"` for LCP candidates.
