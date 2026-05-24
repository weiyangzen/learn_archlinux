# Research: sources/desktop/plasma-workspace/po/tr/docs/kcontrol/fonts/index.docbook

Source group: `group-013065-b69c2dadc985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/tr/docs/kcontrol/fonts/index.docbook`

**Purpose**
- Turkish DocBook user documentation for KDE/Plasma Fonts KCM (`kcm_fonts`), explaining font group selection, global font adjustment, anti-aliasing, and DPI behavior.

**Important symbols / configuration**
- Doc root and metadata:
  - `<article id="fonts" lang="&language;">`
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` via `dtd/kdedbx45.dtd`
  - Language gating entity: `% Turkish "INCLUDE"`
  - Version stamp: `<date>2021‒04‒09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Main structure:
  - `<sect1 id="kcm_fonts">` (overall module)
  - `<sect2 id="fonts-aa">` (anti-aliasing)
  - `<sect2 id="fonts-dpi">` (DPI forcing)
- UI terms/options documented:
  - Font groups (`Genel`, `Eş aralıklı`, `Küçük`, `Araç çubuğu`, `Menü`, `Pencere başlığı`, `Görev çubuğu`, `Masaüstü`)
  - Actions: `Seç…`, `Tamam`, `Tüm Yazıtiplerini Ayarla…`
  - Rendering controls: subpixel rendering, hinting, force DPI
  - Terminal command shown: `xdpyinfo | grep resolution`

**Dependencies**
- KDE DocBook toolchain + KDE entity infrastructure (`&kde;`, `&Qt;`, author entities).
- Local image assets referenced by filename:
  - `main.png`
  - `adjust-all.png`
- External informational links:
  - Wikipedia pages for subpixel rendering, font hinting, DPI.

**Integration role**
- Locale-specific (`po/tr`) end-user help content for Plasma Workspace font settings module.
- Likely built into KDE help/doc packaging, surfaced in Turkish UI/help context.

**Risks / issues to watch**
- Translation drift risk vs current behavior (doc explicitly tied to Plasma 5.20, dated 2021-04-09).
- Mixed-language string appears in DPI section (`Force fonts DPI:` in English inside Turkish doc).
- Duplicate paragraph about filtering monospaced fonts appears twice.
- X-server-centric guidance (`xdpyinfo`) may be incomplete for non-X display stacks.

**Study notes**
- Compare with upstream English source to identify translation inconsistencies and stale UI wording.
- Verify referenced screenshots still match current KCM layout and option names.
- Check whether DPI/anti-aliasing guidance needs Wayland-era clarification in newer Plasma docs.

