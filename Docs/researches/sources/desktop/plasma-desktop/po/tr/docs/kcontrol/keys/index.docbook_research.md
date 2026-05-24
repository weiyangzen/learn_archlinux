# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/keys/index.docbook

Source group: `group-012344-56ec5d557420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/keys/index.docbook`

**Purpose**
- Turkish DocBook user documentation for KDE Plasma keyboard shortcuts settings (`Kısayollar`) in System Settings/KControl.
- Explains shortcut concepts, distinction between Standard vs Global shortcuts, and how to configure bindings (default/custom/alternate).

**Important symbols/configuration**
- Root metadata:
  - `article id="keys"`, language via `lang="&language;"`.
  - Date/version markers: `2018-03-25`, `Plasma 5.12`.
- Localization/entity setup:
  - DocBook doctype `kdedbx45.dtd`.
  - Entity toggles: `% Turkish "INCLUDE"` and `% addindex "IGNORE"`.
  - Frequent KDE entities/macros (`&plasma;`, `&Ctrl;`, `&Meta;`, `&systemsettings;`, etc.).
- Structural IDs used for navigation/anchors:
  - `key-bindings`, `key-bindings-intro`, `key-bindings-use-globapp`, `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`.
- UI-specific documented behavior:
  - Search box for action names/key combos.
  - Global shortcuts by component (`KWin`, `Plasma Masaüstü`).
  - Add/remove component icons and import/export scheme mention.
  - Primary/alternative shortcut editing flow.

**Dependencies**
- KDE DocBook toolchain and entity catalogs (`dtd/kdedbx45.dtd`, shared KDE entity definitions).
- Image assets referenced in-line: `list-add.png`, `remove.png`.
- Terminology and UI strings depend on Plasma/KCM shortcut module behavior.

**Integration role**
- Part of `po/tr` localized docs for Plasma Desktop.
- Provides end-user help content tied to the keyboard-shortcuts KCM, likely consumed by KDE Help Center/doc build pipeline.
- IDs and sectioning support cross-references and stable help navigation.

**Risks**
- Staleness risk: content targets Plasma 5.12 (2018); modern Plasma UI/flows may differ.
- Translation/wording consistency issues (minor typos/orthography like repeated “sütun” misspellings) can reduce clarity.
- If referenced entities/images are missing in build context, doc rendering may fail.
- Ambiguous sentence: “tüm kısayolları yok olarak ayarlayın” appears awkward and may mislead users about import/export behavior.

**Study notes**
- This file is documentation-only (no executable logic), but semantically important for UX guidance.
- Review alongside current shortcuts KCM UI to identify drift between docs and actual behavior.
- If updating, preserve section IDs/entities to avoid breaking links and localization workflows.

