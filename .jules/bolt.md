## 2024-05-23 - [Misleading Image Extensions]
**Learning:** The file `assets/roti_curry.jpg` is actually a WebP image, despite the `.jpg` extension. This can confuse tools and developers who rely on file extensions to determine format.
**Action:** When auditing assets in this codebase, always verify file types using `file` command rather than trusting extensions.

## 2024-05-23 - [Significant Savings on Hero Image]
**Learning:** The hero image `home_img.png` was 792KB. Converting to WebP reduced it to 91KB (88% reduction) with no visible quality loss (quality=80).
**Action:** Always check hero images in static sites; they are often low-hanging fruit for massive performance wins.
