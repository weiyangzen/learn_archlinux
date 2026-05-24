### `sources/base-system/util-linux/po/hr.po` (chunk `00004/00004`)

**Purpose**
- Croatian (`hr`) gettext catalog entries for `util-linux` user-facing CLI text.
- This chunk is heavily focused on `term-utils/*` and `text-utils/*` command help/error/status messages (`script*`, `setterm`, `wall`, `write`, `column`, `more`, `pg`, etc.).

**Important symbols / configuration**
- Standard PO structure: `msgid` (English source), `msgstr` (Croatian translation), with source anchors like `#: term-utils/script.c:934`.
- Translation state markers appear:
  - `#, fuzzy` entries indicate uncertain/outdated translations.
  - Empty `msgstr ""` exists (e.g., `script.c:934`), meaning untranslated string fallback risk.
  - `#~` obsolete entries at end are retained historical translations, not active.
- Plural handling present (`msgid_plural` with `msgstr[0..2]`) for Croatian plural forms.
- Format-string placeholders are widely used (`%s`, `%d`, `%zu`, `%<PRIu64>`, escaped `%%s`) and must stay spec-compatible.

**Dependencies**
- Consumes strings emitted by C sources in `term-utils` and `text-utils`.
- Runtime dependency on gettext/libintl locale loading.
- Build/release tooling depends on PO validity (`msgfmt`-style checks) for placeholder/plural correctness.

**Integration role**
- Provides localized UX for many core utilities (help text, parse errors, runtime status).
- Directly affects CLI usability and diagnostics quality for Croatian-speaking users.
- Acts as a cross-cutting i18n layer rather than feature logic.

**Risks**
- Placeholder mismatch can cause runtime formatting errors or broken output.
- `fuzzy` or empty translations can degrade consistency (mixed English/Croatian).
- Terminology inconsistency across tools (`alias`, `stream`, `separator`, “script/typescript”) may confuse users.
- Obsolete `#~` entries can mislead maintainers during manual edits if not carefully filtered.

**Study notes**
- Prioritize QA on:
  - non-fuzzy + empty `msgstr` completion,
  - strict placeholder parity with `msgid`,
  - plural correctness in Croatian forms.
- Useful review slices in this chunk:
  - terminal session tools: `script`, `scriptlive`, `scriptreplay`;
  - paging/view tools: `more`, `pg`;
  - table/text formatting: `column`, `col*`, `bits`, `hexdump`.
- Treat this as localization data only; behavior must be verified in referenced C files, not inferred from translations alone.
