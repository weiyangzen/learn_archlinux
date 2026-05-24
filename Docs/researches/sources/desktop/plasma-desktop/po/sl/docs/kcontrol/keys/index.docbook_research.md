# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/keys/index.docbook

Source group: `group-012272-f5a181f04958`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/keys/index.docbook`

- **Purpose:** Slovenian DocBook translation for the Plasma/System Settings “Keyboard Shortcuts” help page (`article id="keys"`), explaining standard vs global shortcuts and how to configure bindings.
- **Important symbols/configuration:** Uses KDE DocBook 4.5 variant DTD (`dtd/kdedbx45.dtd`), language/entity toggles in the DOCTYPE block (`%Slovenian "INCLUDE"`), and shared KDE entities (`&plasma;`, `&kde;`, `&Ctrl;`, etc.). Structural IDs include `key-bindings`, `key-bindings-intro`, `key-bindings-standard`, `key-bindings-global`, `key-bindings-use-confkeys`.
- **UI/content mapping:** Documents search fields, action/shortcut columns, component selection for global shortcuts, add/remove component icons, import/export scheme action via `Datoteka`, and custom shortcut capture flow (`Nič` -> `Vnos`).
- **Dependencies:** Depends on KDE documentation entity sets and DocBook toolchain resolution of entities; references image assets `list-add.png` and `remove.png` that must exist in the docs asset path.
- **Integration role:** Part of localized (`po/sl`) end-user documentation shipped with `plasma-desktop`; integrates as one locale-specific page in KDE help generation and packaging.
- **Risks:** Metadata is old (`Plasma 5.12`, `25.03.2018`), so UI behavior/text may be outdated. Some strings look potentially awkward or stale (`ne(none)`, terminology inconsistencies), and any missing entity/asset will break doc build or rendering.
- **Study notes:** Verify against current upstream English source for drift, confirm all section IDs are stable for cross-links, validate DocBook build for unresolved entities/images, and review whether statements like Meta-key menu behavior still match current Plasma versions.

