# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmaccess/index.docbook

Source group: `group-012166-71b60ee547b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmaccess/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook manual page for Plasma System Settings module `kcmaccess` (Accessibility).
- End-user documentation for accessibility features spanning keyboard, mouse, zoom, visual/audio alerts, screen reader, color correction, invert, and pointer-location aid.
- Carries release metadata for **Plasma 6.6** with `<date>2026-05-10</date>`.

**Important symbols / configuration**
- Doc identity and localization:
  - `<article id="kcmaccess" lang="&language;">`
  - DTD: `kdedbx45.dtd`, with Dutch entity include toggled in DOCTYPE block.
- Navigation anchors used as internal integration points:
  - `access-zoom`, `access-bell`, `access-modifier-keys`, `access-keyboard-filters`, `mouse-navigation`, `access-activation-shortcuts`, `access-screenreader`, `access-color-blindness`, `access-invert`, `access-shake-pointer`.
- KDE/Plasma entity usage: `&plasma;`, `&kde;`, `&kwin;`, `&Meta;`, etc., implying shared entity catalogs during doc build.
- Explicit platform/behavior note:
  - Zoom scroll gesture availability is documented as **Wayland-only**.
- External/runtime command references:
  - `spd-say hello` for speech-dispatcher verification.
  - External link to Orca assistive tech article.

**Dependencies**
- Build-time: KDE DocBook toolchain + entity definitions (authors/macros/language entities).
- Runtime conceptual dependencies documented for users:
  - `kwin` compositor effects (zoom sharpening, inversion, daltonization scope).
  - Screen reader stack (`orca`, `speech-dispatcher`, TTS engine such as `espeak`).
- Cross-module relation: aligns with System Settings UI labels and KCM tabs; correctness depends on UI string parity.

**Integration role**
- Acts as localized help content for the Accessibility KCM in Plasma desktop docs.
- Bridges advanced accessibility features to practical user workflows (e.g., sticky keys activation gestures, numeric keypad mouse control, focus/caret tracking while zoomed).
- Serves as behavior contract for what users expect from KCM toggles and shortcuts, especially for accessibility-critical flows.

**Risks / quality observations**
- Contains translator/editor TODO comments and missing explanations (commented blocks for sticky/locking key notifications), indicating partial coverage.
- Some wording/typography inconsistencies and minor likely typos in Dutch text (example: `BOvendien`, mixed term use such as “Samensteltoetsen/Modificatietoetsen”), which can reduce clarity.
- Potential drift risk between documented options and actual UI if KCM evolves (many detailed options documented).
- Accessibility docs are high-impact; inaccurate shortcut/gesture behavior could mislead users who rely on these features.
- External link dependency (Wikipedia) is non-canonical for product docs and could rot/change.

**Study notes**
- This file is unusually feature-dense and includes rationale text (not just control descriptions), useful for understanding intended UX semantics behind KCM options.
- The section structure maps cleanly to UI tabs; IDs can be used to trace corresponding code/UI components in KCM/Plasma.
- Good candidate for follow-up audit:
  - verify commented “missing” items against current KCM UI,
  - run terminology consistency pass across Dutch localization,
  - confirm Wayland/X11 behavior notes against current compositor support.

