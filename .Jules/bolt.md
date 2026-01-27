## 2025-01-27 - Static Asset Optimization Workflow
**Learning:** This project lacks a build system, so image optimization must be done manually (via scripts) and the resulting optimized assets (WebP) must be committed directly to the repo, replacing the originals to save space.
**Action:** When optimizing assets, always create a temporary script to process images, overwrite/replace the files in `assets/`, update references in HTML/CSS, and delete the script/originals before submitting.
