## 2024-05-23 - Flattening Legacy Button Structures
**Learning:** Legacy `div` buttons often nest heading elements (e.g., `<h4>`), which is invalid HTML inside a `<button>`. Flattening this structure requires explicit font-weight styling to match the removed heading's appearance.
**Action:** When converting `div` buttons to semantic `button` tags, inspect children for headings, remove them, and apply their styles directly to the button class.
