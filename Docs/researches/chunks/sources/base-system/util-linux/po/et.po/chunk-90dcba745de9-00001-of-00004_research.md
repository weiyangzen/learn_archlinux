## Chunk: `sources/base-system/util-linux/po/et.po` (bytes 0–262144)

**Purpose**
- Estonian (`et`) gettext catalog for `util-linux` user-facing messages.
- Maps English `msgid` strings to Estonian `msgstr` used by many CLI tools.

**Important symbols / configuration**
- PO header metadata is present:
  - `Project-Id-Version: util-linux 2.11r`
  - `POT-Creation-Date: 2026-04-01`
  - `PO-Revision-Date: 2002-05-19`
  - `Language: et`
  - `Content-Type: text/plain; charset=ISO-8859-15`
- Entry structure uses standard gettext markers:
  - Source refs: `#: path:line`
  - Flags: `#, c-format`, `#, fuzzy`
  - Singular/plural blocks: `msgid` / `msgid_plural` with `msgstr[0]`, `msgstr[1]`
- This chunk includes a very large cross-module surface: `disk-utils/*`, `libfdisk/*`, `libmount/*`, `login-utils/*`, `sys-utils/*`, `misc-utils/*`, `include/*`.

**Dependencies**
- Build/runtime localization stack: gettext tools (`msgfmt`, `msgmerge`) and libintl-compatible runtime lookup.
- Tight coupling to upstream source strings: any changed `msgid` requires merge/update.
- Encoding-dependent rendering because file declares `ISO-8859-15`.

**Integration role**
- Provides localized diagnostics/help for critical system utilities (`fdisk`, `sfdisk`, `mount` paths in `libmount`, `fsck`, `mkfs*`, `login/chsh/chfn`, etc.).
- Affects UX, error comprehension, and operator safety for storage/admin commands.
- Used at runtime when locale selects Estonian.

**Risks observed in this chunk**
- High staleness risk: revision date is old (2002) while POT is recent (2026).
- Many untranslated entries (`msgstr ""`) and many `fuzzy` entries indicate uncertain/obsolete translations.
- Semantic mismatch examples exist (e.g., English “not enough arguments” mapped to Estonian “too many arguments”), which can mislead users.
- Encoding mismatch/mojibake risk is visible in text artifacts, likely from legacy charset handling.
- `c-format` entries require placeholder parity; bad translations can cause runtime formatting issues or incorrect output.

**Study notes**
- Prioritize QA on safety-critical strings (partitioning, wiping, mount/fsck warnings).
- Run gettext validation (`msgfmt -c`) and placeholder checks.
- Consider charset modernization to UTF-8 with careful conversion/testing.
- Because this is chunk `1/4`, conclusions are partial; remaining chunks may define additional headers/forms or newer entries.
