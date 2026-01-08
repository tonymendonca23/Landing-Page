## 2024-01-08 - [Asset Extensions Mismatch]
**Learning:** Found `.jpg` files that were actually WebP internally. This confused initial size analysis.
**Action:** Always verify image headers/magic bytes (or use Pillow `img.format`) before optimizing, rather than trusting extensions.

## 2024-01-08 - [CRLF Line Endings]
**Learning:** `replace_with_git_merge_diff` failed on `index.html` and `style.css` because they used CRLF (Windows) line endings, but the tool expects LF or matching line endings.
**Action:** Use `overwrite_file_with_block` for these files or normalize line endings before applying diffs.
