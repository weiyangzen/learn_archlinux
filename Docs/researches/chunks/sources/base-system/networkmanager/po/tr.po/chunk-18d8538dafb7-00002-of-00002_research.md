## `sources/base-system/networkmanager/po/tr.po` (chunk `262144-523322`, `00002/00002`)

**Purpose**
- Turkish (`tr`) gettext catalog for NetworkManager user-facing text.
- This chunk is largely the latter half of the catalog: long property documentation strings (from `settings-docs.h.in`) plus runtime CLI/TUI messages for `nmcli`, `nmtui`, and `nm-online`.

**Important symbols/configuration in this chunk**
- Core PO fields: `msgid` (source English), `msgstr` (Turkish translation), source refs like `#: src/nmcli/connections.c:...`.
- Many entries are untranslated (`msgstr ""`), especially large settings documentation blocks.
- Several entries are marked `#, fuzzy`, indicating potentially outdated or low-confidence translations.
- Contains many format-sensitive strings with placeholders and escapes:
  - C format placeholders: `%s`, `%d`, `%u`, `%lld`, `%zd`
  - escaped newlines and multi-line help text
  - command literals/options (`--help`, `nmcli connection ...`, `id|uuid|path`, etc.)

**Dependencies**
- GNU gettext toolchain and runtime locale loading (`.po` -> `.mo`).
- Upstream string producers: NetworkManager sources (`src/libnmc-setting/...`, `src/nmcli/...`, `src/nmtui/...`).
- Tight coupling to exact source strings and placeholder semantics in C code.

**Integration role**
- Supplies localized output for:
  - Network settings/property descriptions shown by CLI/editor flows.
  - Command usage/help text for `nmcli`.
  - Interactive labels and prompts in `nmtui`.
  - Error/warning/status messages from network operations.
- Because this is a single catalog, quality here directly affects both scripted CLI discoverability and interactive UX in Turkish.

**Risks observed in this chunk**
- Large untranslated surface area (`msgstr ""`) means mixed-language UX (English docs amid Turkish UI).
- `fuzzy` translations risk semantic drift after upstream string changes.
- Placeholder integrity is critical; mistranslation around `%...` tokens can break formatting or clarity.
- Help/usage strings are long and structured; minor punctuation/order changes can confuse command syntax.
- A few existing translations read awkward or inconsistent terminology, which can reduce operator confidence.

**Study notes**
- Prioritize translation/review of high-impact blocks:
  - `nmcli connection/device/general` usage/help and common errors.
  - frequently surfaced activation/deactivation and Wi-Fi flows.
- Validate with tooling:
  - `msgfmt --check` for format/plural safety.
  - `msgattrib --only-fuzzy` to isolate fuzzy backlog.
  - grep for empty targets to quantify untranslated entries.
- When editing, preserve:
  - placeholders exactly,
  - option literals/command tokens,
  - newline structure in usage text.
