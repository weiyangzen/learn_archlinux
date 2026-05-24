## CHUNK Notes — `sources/desktop/gnome-control-center/po/ko.po` (bytes 0–262144)

### Purpose
Korean localization catalog for `gnome-control-center` using GNU gettext PO format.  
This chunk covers header metadata, translator glossary/rules, and a large set of UI strings across many Settings panels (Apps, Display, Network, Privacy, Power, Printers, Users, etc.).

### Important symbols/configuration
- **PO header fields**: `Project-Id-Version`, bug URL, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`.
- **Translator policy block (comments)**:
  - Terminology normalization (e.g., Airplane Mode, input source, night light, VPN form, tablet distinctions).
  - Search-keyword rule: keep `msgid`/`msgstr` keyword pairs separated by `;`.
- **UI/format-sensitive constructs**:
  - Mnemonics: `_` markers in labels (e.g., `_Cancel`).
  - `msgctxt` for disambiguation (e.g., security, rotation, profile quality).
  - Plurals via `msgid_plural` + `msgstr[0]` (Korean single plural form).
  - Format placeholders: `%s`, `%d`, `%u`, `%1$s`, `%2$s`, `%.2lf`, and escaped percent `%%`.
  - Embedded markup/entities in strings: `<a href=...>`, `<b>...</b>`, `&amp;`.
  - Source references map each message to `.c`, `.blp`, `.ui`, `.desktop.in`, `.xml.in`.

### Dependencies and integration role
- Integrates with gettext/i18n pipeline for GNOME Settings.
- Tightly coupled to source UI definitions and runtime messages from multiple modules/panels.
- Reflects subsystem-facing UX text for components like NetworkManager, VPN/WireGuard, CUPS printing, Thunderbolt/boltd, firmware security, remote desktop, etc.

### Risks
- **High regression risk** if placeholders, mnemonics, or markup are altered incorrectly.
- **Search keyword integrity risk** if semicolon structure changes.
- **Terminology consistency risk** across many domains (security/networking/hardware).
- **Observed potential QA hotspots in this chunk**: occasional awkward/duplicated fragments and wording inconsistencies; these should be validated against upstream English intent.
- **Chunk is incomplete**: ends mid-entry (`cc-fingerprint-dialog.c` message truncated), so final correctness requires chunk 2.

### Study notes
- Prioritize QA on:
  - Placeholder fidelity and plural correctness.
  - Mnemonic collisions in the same dialog.
  - Security/network terms and policy-sensitive wording.
  - Search keyword rows (`*.desktop.in`) for delimiter/coverage correctness.
- When reviewing chunk 2, continue from the truncated fingerprint-dialog message and verify no split-entry corruption at the boundary.
