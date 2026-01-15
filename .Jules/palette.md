## 2024-01-15 - [Focus Indicator Contrast]
**Learning:** Default focus indicators (or ones matching the button color) can become invisible when the button is placed on a background of the same color. Always check the container's background color when defining focus styles.
**Action:** When implementing `:focus-visible` styles, explicitly check the parent container's background and choose a contrasting outline color (e.g., use `var(--main-text)` on colored backgrounds instead of the primary brand color).
