## 2024-05-23 - Image Optimization & CLS
**Learning:** When resizing images (e.g. to 500x500 WebP), existing CSS dimensions (e.g. 480x400) may cause aspect ratio distortion. Always verify and apply 'object-fit: cover' to maintain visual integrity while reaping performance benefits.
**Action:** Always check computed styles for 'width/height' vs natural image dimensions and apply 'object-fit' when standardizing image assets.
