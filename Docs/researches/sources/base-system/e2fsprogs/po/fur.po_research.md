# Research: sources/base-system/e2fsprogs/po/fur.po

Source group: `group-001560-2abf23b01e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/fur.po`

**Purpose**
- Friulian (`fur_IT`) gettext catalog for `e2fsprogs` (notably `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, and misc tools).
- Localizes user-facing diagnostics, prompts, pass summaries, and usage/help text for filesystem check/repair workflows.

**Important symbols / configuration**
- PO header defines locale metadata and behavior:
  - `Language: fur_IT`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2019-07-14`, `PO-Revision-Date: 2020-09-22`
- Critical translator guidance at top explains two nonstandard expansion systems used by `e2fsck`:
  - `@` token expansion (e.g., `@i`, `@b`, `@S`) via `e2fsck/message.c`.
  - custom `%` dynamic expansion (e.g., `%i`, `%b`, `%Iu`, `%D*`) via `print_e2fsck_message()`.
- File includes many `#, c-format` and `#, no-c-format` entries; formatting semantics vary by message origin.

**Dependencies**
- GNU gettext toolchain (`msgid`/`msgstr`, plural handling).
- Runtime message-expansion logic in `e2fsck/message.c` and `e2fsck/problem.c`.
- Error and status text emitted across many source modules (`e2fsck/*`, `misc/*`, `resize/*`, `lib/*`), all mapped through this catalog.

**Integration role**
- Acts as the i18n layer for almost all operator-visible text in ext filesystem lifecycle tools.
- Especially important for interactive repair decisions (`Fix`, `Abort`, `Clear`, etc.) and severe-corruption warnings, where wording directly affects user action.

**Risks**
- Numerous entries in this snapshot still have empty `msgstr` values, so users will see English fallback inconsistently.
- Any placeholder mismatch (`@` tokens or `%` specifiers) can break message rendering or produce misleading diagnostics.
- `problem.c` strings are high-risk because they combine token expansion + runtime values; mistranslation can invert meaning in recovery prompts.
- Some translated phrases appear awkward/inconsistent; in safety-critical repair flows this may reduce operator confidence or cause wrong choices.

**Study notes**
- Treat this file as a correctness-sensitive interface, not just cosmetic localization.
- Priority review targets:
  1. Empty `msgstr` entries.
  2. Messages with `%I*`, `%D*`, `%B`, and multiline warnings.
  3. Interactive prompt/action strings and pass-stage banners.
- Validation should include `msgfmt --check-format` plus targeted runtime spot-checks of `e2fsck` interactive paths.

