# 🎨 UI & Asset Image Prompts

> **Stage 3: Simulation** — Documenting text prompts used to generate visual mockups and image assets.

---

## 🖼️ Active Prompts

### 1. Homepage UI Mockup (`mockup_index.png`)
- **Asset Name:** `mockup_index.png`
- **Target Platform / Screen:** Desktop web homepage (1920x1080)
- **AI Generator:** Midjourney v6 / DALL-E 3
- **Prompt:**
  ```text
  A clean, modern SaaS dashboard homepage UI. Sleek dark mode, neon teal and purple accent colors. Glassmorphism panels, interactive charts and analytics widgets. Ultra high-resolution, vector style, user interface design, no device frame --ar 16:9
  ```
- **Generated Date:** YYYY-MM-DD
- **Linked Asset:** [mockup_index.png](file:///Users/rifaterdemsahin/projects/delivery-pilot-template/3_Simulation/mockup_index.png)

---

### 2. Navigation Menu Mockup (`mockup_navigation.png`)
- **Asset Name:** `mockup_navigation.png`
- **Target Platform / Screen:** Mobile screen viewport (375x812)
- **AI Generator:** Midjourney v6 / DALL-E 3
- **Prompt:**
  ```text
  Mobile app interface showing a slide-out navigation drawer/menu. Clean typography, minimalist design, dark mode HSL tailwind colors. Flat icons, sleek UI, no phone frame --ar 9:16
  ```
- **Generated Date:** YYYY-MM-DD
- **Linked Asset:** [mockup_navigation.png](file:///Users/rifaterdemsahin/projects/delivery-pilot-template/3_Simulation/mockup_navigation.png)

---

## 📌 Guidelines for Image Generation
1. **No Device Frames:** Always request mockups *without* laptop, phone, or tablet frames (unless explicitly required) so the raw UI can be rendered directly.
2. **Aspect Ratios:** Match target displays:
   - `--ar 16:9` for desktop displays.
   - `--ar 9:16` for mobile mockups.
3. **Consistency:** Use consistent keyword modifiers (e.g., `modern UI`, `dark mode`, `glassmorphism`, specific accent hex colors) across prompts to maintain unified aesthetics.

## 2026-12-01 — Delivery Pilot Logo: Compressed Button Variants
- **Source:** `deliverypilot_logo.jpeg` (2048×2048, 2.6 MB, uploaded; checkerboard is baked into the JPEG, not real transparency).
- **Derived (no generation):** `deliverypilot_logo_96.webp` and `deliverypilot_logo_256.webp`: medallion cropped to its circle (x 177–1872, bottom 1896), alpha ellipse mask, WebP q82.
- **Used by:** the bottom-right Delivery Pilot button on every page. Related: [[../4_Formula/specs.md|specified by]] (SPEC-031)
