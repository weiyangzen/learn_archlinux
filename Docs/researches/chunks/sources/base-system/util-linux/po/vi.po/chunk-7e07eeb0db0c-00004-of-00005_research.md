## `sources/base-system/util-linux/po/vi.po` (chunk `00004/00005`)

**Purpose**
- Vietnamese gettext catalog for `util-linux` user-facing CLI text.
- This chunk is dominated by terminal/text utility strings: `agetty`, `mesg`, `script*`, `setterm`, `wall`, `write`, `bits`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, plus some `zramctl`.

**Important symbols/configuration in this chunk**
- `msgid` / `msgstr`: source English vs Vietnamese translation.
- `#, c-format`: format-string-bearing entries (`%s`, `%d`, `%ju`, etc.) that must stay placeholder-compatible.
- `#, fuzzy`: translation marked uncertain/outdated; needs review before being considered final quality.
- `msgid_plural` + `msgstr[0]`: plural handling (Vietnamese often single-form in PO setups).
- `#:` source references (e.g., `term-utils/agetty.c:...`) map strings to code callsites.
- `#~`: obsolete/deleted historical translations retained in PO history, not active runtime messages.

**Dependencies**
- GNU gettext toolchain/runtime (`po` compilation to `mo`, locale selection via environment).
- Tight coupling to source string literals in many `util-linux` C files under `term-utils/` and `text-utils/`.

**Integration role**
- Supplies localized help text, diagnostics, prompts, and status lines for many utilities.
- Acts as a cross-cutting UX layer: any CLI option/help change in C sources must be reflected here to avoid stale localization.

**Risks observed in this chunk**
- High number of `fuzzy` entries suggests drift after upstream message changes.
- Some untranslated/empty `msgstr` remain (English fallback likely).
- Format-string safety risk if placeholders diverge from `msgid` (ordering/count/type).
- Option/help text can become semantically inconsistent when flags evolve (`--table-*`, `script` logging options, etc.).
- Large `#~` obsolete block increases maintenance noise and review difficulty.

**Study notes**
- Prioritize auditing `c-format` + `fuzzy` entries first (highest correctness risk).
- Validate command-line option descriptions against referenced source lines for current behavior.
- Review terminology consistency for terminal/session concepts across `agetty`/`script`/`more`/`column`.
- Keep obsolete `#~` content out of active QA scope unless doing cleanup/refactoring of the PO file.
