# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/keyboard/index.docbook

Source group: `group-012368-292392eb6139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/po/uk/docs/kcontrol/keyboard/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/uk/docs/kcontrol/keyboard/index.docbook)

- **Purpose**: Ukrainian DocBook user documentation for KDE Plasma Keyboard settings module (`System Settings -> Keyboard`), describing behavior and options across three tabs: Hardware, Layouts, Advanced.
- **Important symbols/configuration**:
  - XML/DocBook framing: `article id="keyboard"`, `lang="&language;"`, KDE DocBook DTD `kdedbx45.dtd`.
  - Localization entities: `% Ukrainian "INCLUDE"` and multiple KDE entity refs (`&kde;`, author entities), indicating translation-layer reuse.
  - Version metadata: `date` = 2020-12-05, `releaseinfo` = Plasma 5.21.
  - Functional sections: `sect1 id="hardware"`, `sect1 id="layouts"`, `sect1 id="advanced"`.
  - User-facing option taxonomy includes keyboard model, NumLock startup state, key hold behavior, repeat delay/rate, layout indicator, switching policy scope (application/window/global/desktop), shortcut classes, backup layouts, and XKB advanced options.
- **Dependencies**:
  - KDE DocBook toolchain and entity catalogs.
  - Concepts/features from X11 stack: X.org, XKB, keyboard layout switcher behavior.
  - External reference link to freedesktop XKeyboardConfig documentation.
- **Integration role**:
  - Serves as locale-specific help content for Plasma Desktop documentation packaging.
  - Bridges GUI labels/options to underlying X11/XKB mechanics for Ukrainian users.
- **Risks / maintenance concerns**:
  - Potential staleness: explicitly tied to Plasma 5.21 and X11-centric behavior; may diverge from newer Plasma/Wayland behavior.
  - Hard technical claims (for example layout-count limits, shortcut caveats) may age and require validation against current implementation.
  - Translation drift risk if upstream English docs or UI labels changed.
- **Study notes**:
  - Cross-check this file against current upstream English source for semantic parity and outdated constraints.
  - Verify each documented label matches current UI strings in Ukrainian locale catalogs.
  - Confirm whether X11-only statements need conditional wording or Wayland notes.

