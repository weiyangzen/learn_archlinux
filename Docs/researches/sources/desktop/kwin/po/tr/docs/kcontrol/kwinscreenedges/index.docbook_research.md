# Research: sources/desktop/kwin/po/tr/docs/kcontrol/kwinscreenedges/index.docbook

Source group: `group-011199-9e9ee32d0172`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/tr/docs/kcontrol/kwinscreenedges/index.docbook`

**Purpose**
- Turkish DocBook user documentation page for KWin’s **Screen Edges** settings module in KDE System Settings.
- Explains how users assign actions/effects to screen edges/corners, activation timing, fullscreen behavior, and edge-based desktop switching.

**Important symbols / configuration**
- `<article id="kwinscreenedges" lang="&language;">`: binds this page to the `kwinscreenedges` doc id and language entity.
- DTD/locale entities:
- `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
- `<!ENTITY % Turkish "INCLUDE">` indicates Turkish localization variant is active.
- Metadata:
- `<date>2023‒01‒30</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`.
- Cross-module links and labels:
- `help:/kcontrol/kwineffects/index.html` (Desktop Effects module dependency for available edge actions).
- Mentions related settings in `Pencere Davranışı` (Window Behavior) and `Hareket` tab for snapping.
- User-facing tunables documented here:
- Enable/disable specific edge/corner actions.
- Tiling/snap trigger options and screen-percentage thresholds.
- “Keep active while fullscreen” behavior.
- “Switch desktop on edge” behavior.
- Activation delay and reactivation delay.

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD (`kdedbx45.dtd`).
- Shared DocBook entities (author/language entities such as `&Mike.McBride;`, `&language;`, `&eg;`).
- Runtime help integration via `help:/kcontrol/...` URI targets.
- Functional dependency on KWin/KCM modules (`kwineffects`, window behavior/movement settings) for correctness of referenced options.

**Integration role**
- Serves as localized help content for the KCM page users open from System Settings.
- Connects Screen Edges behavior to related modules (Desktop Effects, Window Behavior), helping users discover prerequisite toggles that affect available context-menu actions.

**Risks / quality concerns**
- Minor wording/typo issue in Turkish string: `kenarar` in “Üst kenarar sürüklenen pencereler” appears incorrect.
- Mixed conjunction language (`or` instead of Turkish `veya`) in one sentence reduces localization consistency.
- Documentation tightly tracks UI labels; if upstream labels/options change, this page can drift and mislead users.
- Some behavior descriptions are high-level and may omit edge cases (multi-monitor specifics not described in this excerpt).

**Study notes**
- This file is documentation-only; no executable logic, but it encodes UX contract and expected option semantics.
- For source research, correlate these labels with actual KCM UI strings and option keys in KWin config to verify mapping and detect stale docs.
- The page indicates a dependency chain: available edge actions are gated by enabled Desktop Effects, which is important for debugging “missing action” reports.

