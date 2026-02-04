## 2024-05-22 - [CLS Prevention in REM-based Layouts]
**Learning:** This codebase uses `rem` for image dimensions in CSS (e.g., `30rem`). To prevent Cumulative Layout Shift (CLS), HTML `width` and `height` attributes must be calculated in pixels (1rem = 16px) matching the CSS values.
**Action:** When optimizing images, always calculate and add explicit pixel dimensions to HTML tags that match the computed CSS size.
