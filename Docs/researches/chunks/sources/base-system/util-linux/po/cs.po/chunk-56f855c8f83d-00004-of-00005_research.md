## `sources/base-system/util-linux/po/cs.po` (chunk `56f855c8f83d-00004-of-00005`)

### Purpose
This chunk is a Czech localization segment for util-linux CLI tools. It maps English `msgid` strings to Czech `msgstr` strings for runtime messages, errors, and `--help` text.

### Important symbols / i18n mechanics
- `msgid` / `msgstr`: source string to translation.
- `msgid_plural` + `msgstr[0..2]`: Czech plural forms.
- `#, c-format`: string contains printf-style placeholders; translation must preserve format semantics.
- `#, fuzzy`: translation likely outdated or approximate.
- `#~`: obsolete/deprecated translation entries kept for reference.
- `#:` references like `term-utils/agetty.c:...`: origin in source files.

### Functional coverage seen in this chunk
- **`term-utils/*`**: `agetty`, `mesg`, `script`, `scriptlive`, `scriptreplay`, `setterm`, `wall`, `write`, `ttymsg`.
- **`text-utils/*`**: `bits`, `col`, `colcrt`, `colrm`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.
- Large amount of option/help text indicates this locale file is tightly coupled to CLI UX and argument surface.

### Dependencies and integration role
- Depends on GNU gettext-style tooling and util-linux build/install locale flow.
- Integrated at runtime via locale selection (`LC_MESSAGES`/`LANG`), replacing English UI text for Czech users.
- Strong coupling to upstream source string stability: any `msgid` change invalidates old mappings and can trigger fuzzy/untranslated states.

### Risks in this chunk
- Presence of `fuzzy` entries suggests possible drift from current behavior/help output.
- At least one empty translation (`msgstr ""` for `option --command and a command after '--' cannot be combined`) implies fallback to English or incomplete localization.
- `c-format` entries are high-risk if placeholders are reordered/omitted incorrectly.
- Very large obsolete `#~` tail increases maintenance noise and review burden.
- Option/help strings are sensitive to argument names; stale translations can mislead users operationally.

### Study notes
- Prioritize QA on:
  1. `fuzzy` + empty translations.
  2. All `c-format` messages for placeholder correctness.
  3. High-impact tools (`agetty`, `script*`, `mount/terminal-facing utilities`) where operator misunderstanding is costly.
- This chunk looks like a mature but aging translation set with active strings mixed with historical residue.
