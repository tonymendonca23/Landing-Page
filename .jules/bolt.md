## 2025-02-19 - Legacy Asset Extensions
**Learning:** Found `assets/roti_curry.jpg` was actually a WebP file masked with a `.jpg` extension. Browsers handle this via content-sniffing, but it can confuse static analysis tools or optimization scripts that rely solely on file extensions.
**Action:** When auditing legacy assets, use content-based verification (magic numbers) rather than trusting file extensions.
