# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/keyboard/index.docbook

Source group: `group-012243-2b493e379b63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/keyboard/index.docbook`

### Purpose
Russian DocBook user documentation for the KDE Plasma Keyboard settings module (`systemsettings`), describing UI behavior and options across three tabs: Hardware, Layouts, Advanced.

### Important symbols / configuration
- Document metadata:
  - `article id="keyboard"` and `lang="&language;"`.
  - `%Russian "INCLUDE"` entity toggle in DOCTYPE block selects Russian language variant.
  - `date`: 5 Dec 2020, `releaseinfo`: Plasma 5.21.
- Section anchors used for structure/navigation:
  - `sect1 id="hardware"`
  - `sect1 id="layouts"`
  - `sect1 id="advanced"`
- Key UI option labels documented (Russian localized strings), including:
  - Hardware model, NumLock startup mode, key-hold action, repeat delay/rate.
  - Layout indicator, switching scope, switching shortcuts, layout ring/primary-vs-spare behavior.
  - Advanced XKB options enablement and external XKeyboardConfig link.

### Dependencies
- DocBook KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
- KDE DocBook entities/macros (`&systemsettings;`, `&plasma;`, `&X11;`, author entities).
- External reference: freedesktop XKeyboardConfig page.

### Integration role
- Acts as localized end-user help content for Plasma System Settings keyboard KCM.
- Mirrors feature behavior and constraints from X11/XKB and Plasma layout-switching logic.
- Provides terminology consistency for Russian UI/help ecosystem.

### Risks / maintenance concerns
- Potential drift from current Plasma behavior (doc pinned to Plasma 5.21).
- X11-centric statements may age poorly if module behavior differs under Wayland.
- Complex layout-ring limits (4 X.org + spare layouts) are implementation-sensitive and prone to becoming outdated.
- Translator comments and phrasing should be checked for UI string parity with current Russian interface labels.

### Study notes
- Good source for mapping legacy keyboard KCM concepts to Russian UX terminology.
- Useful anchors for auditing behavior docs vs implementation:
  - key repeat/hold behavior,
  - per-window/per-app/global layout scope,
  - alternative shortcut limitations (popup/screensaver edge cases),
  - spare layout fallback semantics.
- For modernization review, compare this file against current KCM codepaths and modern docs for X11/Wayland divergence.

