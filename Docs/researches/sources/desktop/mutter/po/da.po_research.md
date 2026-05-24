# Research: sources/desktop/mutter/po/da.po

Source group: `group-011585-906fa2172d0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/cy.po`

- **Purpose**: Welsh (`cy`) gettext catalog for window-manager UI text, errors, keybinding descriptions, theme parser diagnostics, and desktop metadata.  
- **Important symbols/config**: Standard PO header (`Project-Id-Version: metacity`, `Language: cy`, `POT-Creation-Date: 2008-02-05`), many `c-format` strings, many schema/keybinding help strings, and many obsolete `#~` entries.
- **Dependencies**: Consumes msgids from Metacity/Mutter-adjacent C sources, schema XML, `.desktop` files, and UI components; depends on gettext/msgfmt validation for placeholder safety.
- **Integration role**: Supplies runtime Welsh strings for legacy WM flows (session, themes, keybindings, dialogs). In a Mutter tree, this looks largely historical/back-compat rather than current core text.
- **Risks**:  
  - Very old catalog baseline (2008) suggests semantic drift from current Mutter behavior.  
  - High placeholder risk in long `c-format` entries (e.g., spacing/splitting around `%s`), which can break formatting if not validated.  
  - Terminology inconsistency and large obsolete tail increase maintenance cost and translator confusion.
- **Study notes**:  
  - Treat as legacy localization debt candidate.  
  - Run strict `msgfmt --check-format` and placeholder diff checks against template.  
  - Compare active msgids against current POT to measure dead vs live coverage before editing.

## FILE: `sources/desktop/mutter/po/da.po`

- **Purpose**: Danish (`da`) localization for modern Mutter (window management, Wayland/Xwayland settings, keybindings, monitor/workspace behavior, and Mutter Development Kit UI).
- **Important symbols/config**: Header is current (`POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-07`), includes `msgctxt` usage, extensive schema-description strings, keybinding labels, and MDK UI strings.
- **Dependencies**: Tied to `data/*.xml`, `org.gnome.mutter*.gschema.xml.in`, core/backend/wayland/x11 source msgids, and gettext tooling.
- **Integration role**: Primary end-user Danish text layer across compositor CLI options, settings descriptions, shortcuts, monitor naming, and MDK tooling; likely actively shipped.
- **Risks**:  
  - Large, technical security/config strings (Xwayland grab rules, endianness, experimental features) are easy to mistranslate and hard to keep aligned with code semantics.  
  - Terminology policy (`display -> terminal`) may conflict with newer UI wording expectations (`display` as screen/monitor), risking UX ambiguity.  
  - Obsolete block (`#~`) is large, so accidental resurrection/merge noise is possible.
- **Study notes**:  
  - Prioritize validation of `c-format` and schema text accuracy for safety-critical options.  
  - Keep glossary decisions explicit (terminal/skærm/display) across monitor/X11/Wayland contexts.  
  - Prune or isolate obsolete entries periodically to reduce review noise.

