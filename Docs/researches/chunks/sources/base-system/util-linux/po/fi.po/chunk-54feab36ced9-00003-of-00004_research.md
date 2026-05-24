## `sources/base-system/util-linux/po/fi.po` (chunk `524288-786432`, `chunk-54feab36ced9-00003-of-00004`)

**Purpose**
- Finnish (`fi`) gettext catalog for `util-linux`, mapping English `msgid` strings to Finnish `msgstr` for many CLI tools.
- This chunk is heavily focused on runtime/help/error text for `sys-utils`, `term-utils`, and `text-utils`.

**Important symbols/configuration**
- PO constructs present: `msgid`, `msgstr`, `msgid_plural` + `msgstr[0]/[1]`, source refs (`#:`), translator flags (`#, fuzzy`, `#, c-format`, `#, no-c-format`), and obsolete entries (`#~`).
- `c-format` strings are common and include placeholders like `%s`, `%d`, `%ju`, `%<PRIu64>`, so format-specifier integrity is critical.
- Several untranslated entries remain (`msgstr ""`), and many entries are marked `fuzzy` (translation needs review).

**Dependencies**
- Depends on GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) and util-linux runtime locale selection (`setlocale` + translated message lookup).
- Source-location references tie strings directly to C sources (for example `sys-utils/ipcs.c`, `sys-utils/mount.c`, `term-utils/agetty.c`, `text-utils/column.c`).

**Integration role**
- Provides localized UX for command help, diagnostics, warnings, status tables, and interactive prompts.
- Covers a broad command surface in this chunk: IPC tools (`ipcrm/ipcs/lsipc`), IRQ/CPU/memory/ns tools (`irqtop`, `lscpu`, `lsmem`, `lsns`), privilege/namespace tools (`setpriv`, `nsenter`, `unshare`), mount/swap tools, and terminal/text utilities (`agetty`, `script*`, `more`, `pg`, `column`, etc.).

**Risks**
- `fuzzy` translations can be stale vs. current semantics/options.
- Empty `msgstr` values cause fallback to English, producing mixed-language output.
- Placeholder mismatch risk in `c-format` entries can break formatting or cause runtime i18n bugs.
- Some strings explicitly note script/backward-compat formatting (for example `ipcs` output); translation changes can impact parser-dependent users.
- Obsolete `#~` entries indicate churn and potential translation drift if cleanup is not maintained.

**Study notes**
- Prioritize review of `fuzzy` and empty translations in high-impact commands (`mount/umount`, `setpriv`, `unshare`, `ipcs/lsipc`).
- Validate all `c-format` entries with `msgfmt --check-format`.
- For script-sensitive outputs, compare translated vs. original wording/structure before accepting updates.
- Since this is chunk 3/4, final quality assessment needs full-file pass (header metadata, plural rules, and cross-chunk consistency).
