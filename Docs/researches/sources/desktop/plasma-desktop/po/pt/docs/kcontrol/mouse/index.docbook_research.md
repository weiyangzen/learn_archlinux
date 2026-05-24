# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/mouse/index.docbook

Source group: `group-012199-3a751a1b61e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/mouse/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook user documentation for KDE Plasma’s Mouse settings module in `System Settings`.
- Explains end-user behavior and tuning for pointer devices (mouse/trackball/touchpad) across tabs: **General**, **Advanced**, and **Mouse Navigation** (keyboard mouse emulation).

**Important symbols / configuration**
- Doc metadata and localization:
  - `<!ENTITY % Portuguese "INCLUDE">` and `lang="&language;"` indicate language-scoped build behavior.
  - `<date>2016-06-01</date>`, `<releaseinfo>Plasma 5.6</releaseinfo>` provide version/time context.
- Structural anchors used for intra-doc navigation and external linking:
  - Article/section IDs: `mouse`, `kcm_mouse`, `mouse-general`, `mouse-advanced`, `mouse-navigation`.
  - Term anchor: `id="peripherals-mouse-acceleration"`.
- UI labels documented (translated) include:
  - Button mapping (left-handed mode), wheel direction inversion, single vs double click open behavior.
  - Pointer acceleration, acceleration threshold/sensitivity, double-click interval, drag start time/distance, wheel scroll lines.
  - Keyboard mouse controls and acceleration profile parameters (delay, repeat interval, acceleration time, max speed, profile).

**Dependencies**
- Depends on KDE DocBook toolchain/DTD:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- Uses KDE documentation entities/macros (`&systemsettings;`, `&LMB;`, `&RMB;`, etc.), implying shared entity definitions from the KDE docs framework.
- Functionally tied to corresponding KCM UI strings/settings semantics, but this file itself is documentation content only.

**Integration role**
- Acts as localized help content for the Plasma mouse KCM documentation set.
- Linked section IDs and terminology are part of the user-help integration path (likely shown in KDE Help / context help for settings panels).

**Risks**
- **Staleness risk:** release metadata is Plasma 5.6 (2016), so UI behavior/options may have diverged in newer Plasma.
- **Terminology drift risk:** translated labels must match current UI strings; mismatch harms discoverability.
- **Semantic accuracy risk:** guidance on acceleration/threshold values may be outdated for modern input stacks (e.g., libinput-era behavior changes).

**Study notes**
- Treat this as **localized UX documentation**, not implementation.
- When auditing or updating, cross-check:
  1. Section IDs and link targets remain valid.
  2. Portuguese labels exactly mirror current UI wording.
  3. Input behavior descriptions (single/double click, drag thresholds, keyboard mouse) still reflect actual KCM/runtime behavior.

