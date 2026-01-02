## 2024-05-23 - Manual Image Optimization Workflow
**Learning:** This project lacks a build system (like Webpack or Vite), so image optimization requires manual scripts.
**Action:** Created `optimize_images.py` to automate conversion to WebP using Pillow, but this script is transient. Future optimizations should consider checking in a permanent utility script or creating a pre-commit hook if image changes are frequent.
