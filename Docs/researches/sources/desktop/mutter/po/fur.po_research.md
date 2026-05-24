# Research: sources/desktop/mutter/po/fur.po

Source group: `group-011591-2b50221d115d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/fi.po`
- **Purpose**: Finnish gettext catalog for Mutter UI strings (keybindings, settings schema text, CLI/help text, runtime errors, MDK UI).
- **Important symbols/config**:
  - Header tracks modern template sync: `POT-Creation-Date: 2025-09-02`, `PO-Revision-Date: 2025-09-02`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contains `#, fuzzy` entries and multiple untranslated `msgstr ""` blocks (notably newer schema/help text).
  - Extensive `#~` obsolete history from older Metacity/Mutter eras.
- **Dependencies**:
  - Gettext/intltool pipeline (`msgid`/`msgstr`, `msgctxt`, `c-format`).
  - Source string anchors span `data/*.xml`, `data/*.gschema.xml.in`, and `src/*` C modules.
- **Integration role**: Produces Finnish localization artifacts consumed by Mutter/MDK at runtime; also documents expected wording for command-line options and settings descriptions.
- **Risks**:
  - Fuzzy/untranslated entries can ship English fallback or semantically stale Finnish.
  - `c-format` entries must preserve placeholders exactly.
  - Security/advanced settings strings are long; mistranslation could mislead admin behavior.
- **Study notes**: Good file for analyzing translation debt in a mostly up-to-date locale (modern headers + partial lag on new strings).

---

### `sources/desktop/mutter/po/fr.po`
- **Purpose**: French localization catalog for current Mutter branch.
- **Important symbols/config**:
  - Very recent sync (`POT-Creation-Date: 2026-02-28`, revision `2026-03-03`), marked `X-DamnedLies-Scope: partial`.
  - `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Includes newer keys absent in older locales (e.g., Xwayland scaling factor, newer MDK monitor/keymap menu items).
  - Has minor apparent semantic anomalies in a few translations (e.g., workspace-above/below strings mapping to “espace de travail 1”).
- **Dependencies**:
  - Same gettext chain plus GNOME Damned Lies workflow metadata.
  - Tight coupling to current source references and line positions.
- **Integration role**: High-coverage localization likely close to release quality for modern Mutter features.
- **Risks**:
  - “Partial” scope plus subtle mistranslations can regress UX despite high completeness.
  - Large policy/security descriptions (Xwayland grabs/endianness) require precision.
- **Study notes**: Useful baseline “modern, mostly complete” locale for cross-checking other languages.

---

### `sources/desktop/mutter/po/fur.po`
- **Purpose**: Friulian translation catalog for Mutter and MDK.
- **Important symbols/config**:
  - Updated against `POT-Creation-Date: 2025-10-14`.
  - Includes broad coverage of modern settings and experimental feature descriptions.
  - Header lacks explicit `Plural-Forms` field in shown snippet (potentially inherited/default handling elsewhere in toolchain).
- **Dependencies**:
  - Standard gettext workflow with many `c-format` and schema description strings.
  - Bound to same source domains (`data/*`, `src/*`, `mdk/*`).
- **Integration role**: Enables minority-language UX coverage for full compositor/settings surface.
- **Risks**:
  - Long translated technical paragraphs increase risk of drift from source nuance.
  - If plural metadata is truly absent in final file, plural handling may rely on defaults/tool behavior.
- **Study notes**: Strong example of deep translation coverage in a smaller locale; good for terminology consistency study.

---

### `sources/desktop/mutter/po/ga.po`
- **Purpose**: Irish catalog from an older Mutter/Metacity code generation era.
- **Important symbols/config**:
  - Very old snapshot (`POT-Creation-Date: 2013-08-26`).
  - Legacy source refs like `../src/...xml.in.h` and old module layout.
  - Many untranslated `msgstr ""` entries across keybindings, diagnostics, and theme parser errors.
  - `Plural-Forms` uses 5-form Irish rule.
- **Dependencies**:
  - Historical gettext/intltool extraction style (`*.in.h`) rather than current GNOME PO references.
  - Includes many strings for subsystems removed/refactored in newer Mutter.
- **Integration role**: Primarily archival or heavily outdated localization relative to current codebase.
- **Risks**:
  - High mismatch with modern Mutter strings/features.
  - Incomplete translation for many runtime/error messages.
  - Potential confusion if reused without rebase to current POT.
- **Study notes**: Key file for migration-gap analysis between legacy and modern localization infrastructure.

---

### `sources/desktop/mutter/po/gd.po`
- **Purpose**: Scottish Gaelic catalog for a 2018-era Mutter snapshot.
- **Important symbols/config**:
  - Header shows malformed duplication around plural-form lines (`(n > 2 && n < 20) ? 2: 3;` repeated outside field context), indicating possible metadata hygiene issue.
  - Mixed completeness: many core navigation/window strings translated; many system/error/CLI strings empty.
  - Uses transitional source layout (newer than `ga.po`, older than current).
- **Dependencies**:
  - Gettext integration with references across `data/*`, `src/core/*`, `src/backends/*`.
- **Integration role**: Partial localization coverage for older branch; not current-feature complete.
- **Risks**:
  - Header formatting irregularities can break strict tooling/parsers.
  - Missing translations in diagnostic paths reduce Gaelic UX consistency.
- **Study notes**: Good candidate for QA on PO header validity before any merge/reuse.

---

### `sources/desktop/mutter/po/gl.po`
- **Purpose**: Galician translation catalog, current and actively maintained.
- **Important symbols/config**:
  - Recent sync (`POT-Creation-Date: 2026-02-28`, revision `2026-03-06`).
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contains modern metadata (`X-DL-*` fields from Damned Lies) and broad feature coverage.
  - Experimental-features description appears shorter than newer full English variants (possible intentional or lagged subset).
- **Dependencies**:
  - Standard GNOME gettext pipeline; broad references to keybindings, schemas, MDK UI, backend/runtime messages.
- **Integration role**: Near-current production localization for modern Mutter.
- **Risks**:
  - Long technical/security strings still susceptible to subtle semantic drift.
  - Potential source-version mismatch if POT gained new experimental keywords after translation freeze.
- **Study notes**: Strong “current-state” locale for comparing terminology quality and completeness against `fr.po` and `fi.po`.

