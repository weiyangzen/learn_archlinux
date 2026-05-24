# Research: sources/desktop/kwin/po/sl/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011163-d741023fad39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/windowbehaviour/index.docbook`

- **Purpose**: Slovenian DocBook user documentation for KDE Plasma/KWin “Window Behavior” settings module (`kcontrol`/System Settings), explaining focus policy, titlebar/window mouse actions, movement snapping, and advanced behaviors.
- **Document scope**: End-user behavior reference, not executable logic. It maps UI options to expected behavior and constraints (for example KWin-only applicability, multi-screen conditional options, X11-only remember-position feature).
- **Important symbols/configuration**:
  - Root metadata: `<article id="windowbehaviour" ...>`, `<date>31.08.2022</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`.
  - Section anchors used for internal links/integration: `focus`, `focus-focuspolicy`, `focus-focusstealing`, `titlebar-actions`, `window-actions`, `movement`, `advanced`, `advanced-placement`, `advanced-remember-positions`.
  - Entity-driven tokens/macros: `&kwin;`, `&plasma;`, `&Alt;`, `&Tab;`, `&ie;`, `&eg;`, `&npr;`.
  - UI option surface is encoded in many `<guilabel>` values (focus modes, raise/lower, opacity, snap zones, placement policies).
- **Dependencies**:
  - KDE DocBook DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` with `dtd/kdedbx45.dtd`.
  - External entity definitions (language/authors/common KDE entities) must be available at build/render time.
  - KDE docs toolchain that resolves `linkend` cross-references and entity substitutions.
- **Integration role**:
  - Localized (`po/sl`) documentation consumed by KDE help/documentation system.
  - Tied to KWin settings UI semantics; serves as the Slovene explanation layer for the same option model exposed in Plasma settings.
- **Risks / quality flags**:
  - Likely translation/typo issues in labels that may mismatch UI strings (examples visible in text: `Srrednja`, `Ekstemna`, `prejš¡njo`).
  - Terminology inconsistency (`Fokus pod miško` vs phrasing around “izostritev”) can confuse users and weaken searchability.
  - Behavior notes are version-sensitive (`Plasma 5.26`, X11/Wayland caveat); can drift if KWin behavior/UI changes.
  - If `linkend` IDs are renamed upstream, internal links can break.
- **Study notes**:
  - This file is best treated as a structured option catalog of KWin behavior policies.
  - Useful extraction targets for research indexing: focus policy matrix, raise policy, click/wheel action tables, placement policy list, virtual desktop behavior choices.
  - For validation, compare each `<guilabel>` against current KWin UI strings and current platform behavior (especially Wayland notes).

