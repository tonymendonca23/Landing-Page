## 2024-05-22 - Legacy Div Buttons
**Learning:** Found a pattern of buttons implemented as `<div class="btn"><h4>Text</h4></div>`. This prevents keyboard access and screen reader support.
**Action:** When refactoring these, replace with `<button type="button">`, remove the inner `<h4>`, and explicitly add `font-weight: bold; font-family: inherit;` to the button class to maintain visual consistency.
