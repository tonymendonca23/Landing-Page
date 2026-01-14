## 2024-01-14 - Image Optimization in Static Sites
**Learning:** Even in simple static sites, ensuring images have explicit `width` and `height` attributes is crucial for preventing Cumulative Layout Shift (CLS), but intrinsic dimensions often conflict with CSS-imposed aspect ratios.
**Action:** Always verify the "visual" aspect ratio versus the "intrinsic" aspect ratio. If they differ, `object-fit: cover` is mandatory in CSS to prevent distortion when applying intrinsic dimensions to HTML attributes.
