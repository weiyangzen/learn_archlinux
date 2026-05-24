# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/keys/index.docbook

Source group: `group-012244-c7515ab2dcc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/keys/index.docbook`

**Purpose**
- Russian DocBook documentation page for KDE Plasma System Settings module on keyboard shortcuts (`Комбинации клавиш`).
- Explains concepts and UI behavior for application shortcuts vs global shortcuts, and how users configure bindings.

**Important symbols / configuration**
- DocBook article metadata: `id="keys"`, `lang="&language;"`, date `25 марта 2018 г.`, release `Plasma 5.12`.
- DTD and entities:
  - Public DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - External DTD file: `dtd/kdedbx45.dtd`
  - Entity toggles: `%Russian "INCLUDE"` and `%addindex "IGNORE"`.
- KDE/XML entities used heavily: `&plasma;`, `&kde;`, `&systemsettings;`, key entities like `&Ctrl;`, `&Alt;`, `&Shift;`, `&Meta;`.
- Structural IDs likely used for linking/navigation:
  - `key-bindings`, `key-bindings-intro`, `key-bindings-use-globapp`,
  - `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`.
- UI asset references in global shortcuts section: `list-add.png`, `remove.png`.

**Dependencies**
- Requires KDE DocBook toolchain and entity definitions from the referenced KDE DTD.
- Depends on image assets (`list-add.png`, `remove.png`) being available in expected docs resource paths.
- Relies on shared KDE entity catalogs for macro expansion of product names and key symbols.

**Integration role**
- Part of localized (`po/ru`) end-user documentation for Plasma Desktop control modules.
- Serves as translated guidance mapped to the System Settings “Shortcuts” UI, including search, component selection, import/export schemes, and default/custom/secondary bindings.

**Risks / maintenance concerns**
- Content is tied to `Plasma 5.12`; UI or behavior may have drifted in newer Plasma versions.
- Potential mismatch risk between translated labels and current UI strings (`Действие`, `Глобальная`, `Дополнительная`, `Файл`).
- If referenced icons or entities are renamed/removed upstream, build/render failures or broken visuals can occur.
- Translator/reviewer metadata is static; ownership may be outdated for future updates.

**Study notes**
- Conceptual distinction presented: “application” shortcuts are still effectively global in mechanism, but semantically scoped to common app actions.
- Documents two binding slots per action (primary and secondary/alternative).
- Explicitly notes default `Meta` behavior (opens application menu), useful when auditing keybinding defaults.
- Useful anchor file for comparing localization accuracy against upstream English source and for checking doc/UI parity after shortcut module changes.

