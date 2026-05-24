# Research: sources/desktop/kwin/po/ru/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-011139-3fde5e80ef0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/po/ru/docs/kcontrol/windowbehaviour/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ru/docs/kcontrol/windowbehaviour/index.docbook)

**Purpose**
- Russian DocBook help article for KDE System Settings module “Window Behavior” (KWin, Plasma 5.26).
- Documents end-user semantics for focus, titlebar actions, window actions, movement/snapping, and advanced behavior.
- Acts as localized UX/spec narrative rather than executable logic.

**Important symbols / configuration surface**
- XML/DocBook anchors and metadata:
  - `article id="windowbehaviour"`, section ids like `focus`, `titlebar-actions`, `window-actions`, `movement`, `advanced`.
  - Release metadata: date `31 августа 2022 г.`, `releaseinfo` = `Plasma 5.26`.
  - DTD/entity setup: KDE DocBook variant (`kdedbx45.dtd`), Russian language entity include.
- Large option matrix described in prose, including:
  - Focus policies (6 modes), focus-stealing prevention levels (`Нет` → `Очень высокий`).
  - Raising behavior, multi-screen focus behavior.
  - Mouse gesture/action mappings on titlebar/frame and inactive windows.
  - Placement strategies for new windows, shading/unshading behavior, virtual desktop handling.
- Cross-reference anchors (`linkend`) connect related subsections (for example `advanced-unshading`, `focus-multiscreen`).

**Dependencies**
- Depends on KDE documentation toolchain (DocBook DTD/entities/macros).
- Semantically depends on KWin/System Settings UI labels and behavior staying in sync.
- References behavior in related modules/features (Notifications, Screen Edges, Special Window Settings) but does not implement them.

**Integration role**
- Part of Russian localization docs under `po/ru`; likely compiled into KDE Help Center/System Settings help.
- Provides user guidance that mirrors KCM tab layout, so it is a support layer for discoverability and correct configuration usage.
- Useful as a source-of-truth for expected UX behavior during localization QA and regression checks.

**Risks / maintenance concerns**
- High drift risk against current UI/backend behavior (especially after Plasma/KWin changes).
- Mixed terminology and translated/untranslated labels (example: `Double-click`) can confuse users and translators.
- Contains platform caveat (“remember window geometry” only on X11, not Wayland); this is version-sensitive and easy to become stale.
- Duplicate/near-duplicate keywords and dense option lists increase translation consistency burden.

**Study notes**
- For deeper repo research, map each documented option group to actual KWin KCM code/config keys to detect doc-code mismatches.
- Treat this file as behavioral documentation scope, not implementation evidence.
- Good candidate for structured extraction: section id → UI tab/group → option enum set.

