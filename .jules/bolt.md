# Bolt's Journal

## 2025-05-15 - [Mismatched Image Extensions and Missing Dimensions]
**Learning:** Found a `.jpg` file that is actually a WebP image, and images missing explicit dimensions relying solely on CSS.
**Action:** Always verify image headers and add explicit `width` and `height` attributes to HTML even if CSS overrides them, to prevent layout shifts.
