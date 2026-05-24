# Research: sources/desktop/plasma-workspace/po/uk/docs/kcontrol/componentchooser/index.docbook

Source group: `group-013081-d63276f5d17c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/componentchooser/index.docbook`

**Purpose**
- Ukrainian DocBook help page for KDE System Settings module “Default Applications” (`id="default-components"`).
- Explains what “components” are and how users choose default apps for core actions (web, files, mail, terminal, map, dialer).

**Important symbols / configuration**
- DocBook setup:
  - XML declaration + KDE DocBook doctype: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - DTD path: `dtd/kdedbx45.dtd`
  - Entity toggles: `% Ukrainian "INCLUDE"` and `% addindex "IGNORE"`
- Entity usage indicates shared KDE doc infra:
  - `&language;`, `&kde;`, `&Burkhard.Lueck;`, `&Burkhard.Lueck.mail;`
- Metadata:
  - Date: `12 січня 2022 року`
  - Release: `Плазма 5.24`
  - Keywords: KDE / System Settings / component
- UI strings documented:
  - Component list (browser, file manager, mail client, terminal, map, dialer)
  - Manual app selection via `Інше...` and dialog label `Виберіть програму`

**Dependencies**
- KDE documentation toolchain and entity catalogs (for author/language/product entities).
- DocBook XML parser/renderers used by KDE help systems (e.g., KHelpCenter/System Settings help integration).

**Integration role**
- Localized end-user documentation bound to the `componentchooser` KCM.
- Complements UI behavior by documenting dropdown-based default app assignment and manual override flow.

**Risks**
- Version drift: text tied to Plasma 5.24; module options may differ in newer Plasma versions.
- Localization drift: translated strings may diverge from current UI labels, reducing help-to-UI match.
- Structural risk is low (content-only file, no runtime logic), but malformed entities/DocBook tags would break doc build/render.

**Study notes**
- Validate against current English source for parity (especially component names and “Other…” flow).
- Check whether “Map” and “Dialer” options still exist in target Plasma version; these are common churn points in settings docs.
- If updating, preserve entity-based conventions and metadata consistency with KDE docs style.

