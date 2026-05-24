# Research: sources/desktop/kwin/po/id/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011044-3fb534184f56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/id/docs/kcontrol/windowbehaviour/index.docbook`

- **Purpose**
  - Indonesian DocBook documentation page for KWin “Window Behavior” settings in KDE System Settings.
  - Explains user-facing behavior controls: focus policy, titlebar/window mouse actions, moving/snap zones, and advanced placement/shading options.

- **Important symbols/configuration**
  - Doc root and metadata: `<article id="windowbehaviour" ...>`, `<date>14-07-2015</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>`.
  - Localization/doc infra markers: `<!ENTITY % Indonesian "INCLUDE">`, `lang="&language;"`.
  - Key section IDs used for anchors/navigation:
    - `window-behavior`, `action-focus`, `action-focus-focuspolicy`, `action-focus-focusstealin`, `action-focus-raisingwindow`
    - `titlebar-actions`, `window-actions`, `action-moving`, `action-advanced`
  - Enumerated configuration content includes:
    - Six focus policies (click-focus, focus-follows-mouse variants, under-mouse variants).
    - Focus-stealing prevention levels (`Nihil` → `Ekstrem`).
    - Mouse/button action mappings for titlebar/frame/window interior.
    - Snap-zone controls (screen edge, window, center, overlap-only).
    - Advanced options: shade hover, window placement policy, utility-window hiding.

- **Dependencies**
  - Depends on KDE DocBook variant DTD: `dtd/kdedbx45.dtd`.
  - Uses KDE/XML entities/macros (`&kde;`, `&kwin;`, `&Alt;`, `&Tab;`, `&ie;`, `&eg;`, etc.), so it relies on KDE doc entity definitions/toolchain.
  - Tied to KWin feature semantics; text is meaningful only when KWin is the active window manager (explicitly noted in doc).

- **Integration role**
  - Part of KDE localized documentation tree (`po/id`), likely surfaced in Help Center/System Settings help.
  - Provides translator-maintained user guidance, not runtime logic.
  - Section IDs likely support cross-linking and stable anchors from other docs/UI help entry points.

- **Risks**
  - **Staleness risk:** release marker is Plasma 5.3 (2015); behavior/options may have diverged in newer Plasma/KWin versions.
  - **Translation quality/consistency risk:** multiple awkward or possibly incorrect phrases; one duplicate action label (`Naikkan`) appears where resize behavior is described, suggesting potential mistranslation.
  - **Coverage gaps:** inline `FIXME` comments indicate missing documented actions/options (wheel behaviors, opacity, desktop moves, etc.).
  - **Terminology drift:** mixed terms (`window`, `pelayang`, `tirai`, etc.) may reduce clarity for users.

- **Study notes**
  - Treat this file as **documentation artifact** for UX semantics, useful for understanding intended settings model and option taxonomy.
  - For behavior verification, cross-check with current KWin source/UI because this doc is historical and partially incomplete.
  - If using for localization QA, prioritize `FIXME` regions and suspicious action-label mismatches first.

