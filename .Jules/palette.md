## 2024-05-22 - Refactoring Legacy Div Buttons
**Learning:** Legacy buttons implemented as divs often wrap H4 tags; converting to semantic buttons loses typography settings.
**Action:** When refactoring to <button>, explicit font-family: inherit and font-weight properties are required on the button class.
