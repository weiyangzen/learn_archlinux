# Research: sources/desktop/kwin/po/nl/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011099-4e96504e4749`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/docs/kcontrol/windowbehaviour/index.docbook`

**Purpose**  
Dutch DocBook documentation for KDE Plasma/KWin “Window Behavior” settings module (`Venstergedrag`). It explains UI options and expected behavior for focus, titlebar/window mouse actions, movement/snapping, and advanced placement/desktop rules.

**Important symbols / configuration surfaces**  
- Root metadata: `<article id="windowbehaviour" ...>`, `<date>2022-08-31</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`.
- Localization/entity wiring: DocBook DTD include + language entity block (`% Dutch "INCLUDE"`), KDE entities like `&kwin;`, `&plasma;`, `&Alt;`.
- Structural anchors used for navigation and cross-links: `sect2/sect3` IDs such as `focus`, `focus-focuspolicy`, `advanced-placement`, `advanced-remember-positions`, `advanced-unshading`.
- UI-facing option vocabulary is encoded mostly via `<guilabel>` and `<variablelist>` entries, mapping directly to settings users see in System Settings.
- Cross-references rely on `linkend` integrity (e.g., link to `focus-multiscreen`, `advanced-unshading`).

**Dependencies**  
- KDE DocBook toolchain and DTD: `dtd/kdedbx45.dtd`.
- KDE documentation entity catalogs (author and product entities).
- Runtime conceptual dependency on KWin behavior/features (X11/Wayland distinctions are documented in text, e.g., remembered window positions only on X11).

**Integration role in repository**  
- Acts as localized end-user documentation for KWin configuration UI, likely packaged with other `po/nl/docs/...` assets.
- Supports help-center/manual rendering rather than executable logic; correctness here affects user guidance and discoverability of related modules (Window Rules, Screen Edges, Notifications).

**Risks / quality concerns**  
- Terminology consistency risk: some labels/phrasing appear inconsistent or typo-prone (example: “Titelbalbalkacties” vs expected “Titelbalkacties”), which can diverge from actual UI labels.
- Behavior docs can drift from implementation over Plasma releases (this file is tagged Plasma 5.26).
- Cross-link fragility: broken `linkend` IDs would degrade rendered navigation.
- Mixed references to platform-specific behavior (X11-only notes) can mislead if UI/runtime changes are not kept current.

**Study notes**  
- Treat this as a UI contract document: each `<guilabel>` corresponds to a user-visible control and should be validated against current KCM strings.
- For future audits, prioritize: ID/link consistency, terminology parity with Dutch UI translations, and release-version alignment with actual KWin behavior.
- The file is rich in behavioral edge cases (focus stealing prevention, multi-screen focus, virtual desktop activation policy), useful when tracing user-reported “window focus” issues.

