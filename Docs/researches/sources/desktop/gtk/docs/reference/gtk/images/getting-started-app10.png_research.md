# Research: sources/desktop/gtk/docs/reference/gtk/images/getting-started-app10.png

Source group: `group-010428-e45da5695063`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/gtk/docs/reference/gtk/images/getting-started-app10.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/images/getting-started-app10.png)
- **Purpose**: Static screenshot asset for GTK “getting-started” reference docs (step `app10` in sequence).
- **Important symbols/config**:
  - PNG `IHDR`: `614x406`, `8-bit`, `color_type=6 (RGBA)`, `compression=0`, `filter=0`, `interlace=0`.
  - Chunks: `IHDR(1)`, `bKGD(1)`, `pHYs(1)`, `tIME(1)`, `IDAT(21)`, `IEND(1)`.
  - `pHYs`: `2835x2835`, unit `1` (meter) ≈ 72 DPI.
  - `tIME`: `2014-04-17 20:16:04 UTC`.
  - Size/hash: `167,805 bytes`, SHA-256 `afaa0d62...cec3e3c`.
- **Dependencies**: Any PNG-capable renderer in the docs build/view pipeline (browser, image loaders).
- **Integration role**: Doc page visual evidence for a specific tutorial step; likely referenced by HTML/XML/doc tooling by filename.
- **Risks**:
  - Larger than sibling images (performance and page weight risk).
  - Embedded timestamp can hurt reproducible artifacts.
  - UI screenshot may be stale vs current GTK visuals.
- **Study notes**:
  - Confirm actual doc references (`app10`) and ordering consistency with neighboring images.
  - Consider lossless optimization + optional metadata stripping if reproducibility/size matters.

---

### FILE: [sources/desktop/gtk/docs/reference/gtk/images/getting-started-app2.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/images/getting-started-app2.png)
- **Purpose**: GTK getting-started screenshot asset for step `app2`.
- **Important symbols/config**:
  - PNG `IHDR`: `652x489`, `8-bit`, `RGBA`, non-interlaced.
  - Chunks: `IHDR(1)`, `sBIT(1)`, `tEXt(2)`, `IDAT(1)`, `IEND(1)`.
  - `tEXt`:
    - `Software=gnome-screenshot`
    - `Creation Time=Sun 10 May 2020 06:47:59 PM EDT`
  - Size/hash: `7,246 bytes`, SHA-256 `4ed826df...b9db17d`.
- **Dependencies**: PNG decoding support in docs output target.
- **Integration role**: Early-step tutorial screenshot; naming implies sequence linkage with other `getting-started-app*.png`.
- **Risks**:
  - Embedded local-time metadata leaks environment/timezone context.
  - If docs expect exact UI version, screenshot drift risk over time.
- **Study notes**:
  - Timestamp close to `app3` suggests same capture session; good for consistency.
  - Very small size suggests efficient compression; likely low optimization urgency.

---

### FILE: [sources/desktop/gtk/docs/reference/gtk/images/getting-started-app3.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gtk/images/getting-started-app3.png)
- **Purpose**: GTK getting-started screenshot asset for step `app3`.
- **Important symbols/config**:
  - PNG `IHDR`: `652x499`, `8-bit`, `RGBA`, non-interlaced.
  - Chunks: `IHDR(1)`, `sBIT(1)`, `tEXt(2)`, `IDAT(5)`, `IEND(1)`.
  - `tEXt`:
    - `Software=gnome-screenshot`
    - `Creation Time=Sun 10 May 2020 06:47:24 PM EDT`
  - Size/hash: `39,268 bytes`, SHA-256 `d7bec7cc...e1a50d55`.
- **Dependencies**: Standard PNG support in documentation render targets.
- **Integration role**: Sequential tutorial illustration (`app3`) likely paired with textual step progression.
- **Risks**:
  - Metadata embeds local creation time (non-reproducible build artifact concern).
  - Size notably larger than `app2`; if many such assets are loaded together, cumulative doc weight grows.
- **Study notes**:
  - Same capture tool/session family as `app2`; supports stylistic continuity.
  - If deterministic docs are desired, normalize/strip `tEXt` metadata across screenshot set.

