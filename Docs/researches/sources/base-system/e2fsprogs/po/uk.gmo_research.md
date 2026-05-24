# Research: sources/base-system/e2fsprogs/po/uk.gmo

Source group: `group-001574-68eb652f2b3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/uk.gmo`

**Purpose**
- Compiled GNU gettext catalog (`.gmo`) for Ukrainian (`Language: uk`) localization of `e2fsprogs`.
- Provides runtime translations for user-facing messages from tools like `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `e2label`, and related fsck/ext utilities.

**Important symbols / configuration observed**
- Gettext metadata present in catalog header:
  - `Project-Id-Version: e2fsprogs 1.47.2-rc1`
  - `PO-Revision-Date: 2024-11-30`
  - `Language: uk`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=3; ...`
- Message corpus includes:
  - Operational prompts, warnings, fatal errors, usage/help text, recovery guidance.
  - Heavy use of format placeholders (`%s`, `%d`, `%u`, `%llu`, etc.) and e2fsck tokenized fragments (`@i`, `@b`, `@S`, etc.).

**Dependencies**
- Consumed via gettext/libintl at runtime (locale lookup using current `LANG/LC_*`).
- Semantically tied to message IDs in e2fsprogs source; correctness depends on msgid/msgstr and format-specifier compatibility.

**Integration role**
- Localization layer only; no filesystem logic.
- Loaded by binaries when Ukrainian locale is active, controlling CLI UX, diagnostics, and repair guidance text.
- Because it is compiled (`.gmo`), it is typically generated from editable `.po` during build/packaging.

**Risks**
- **Format-string mismatch risk** (high impact): any placeholder count/type mismatch can cause malformed output or runtime issues.
- **Drift risk**: upstream msgid changes in e2fsprogs may leave stale/partial translations if catalog regeneration is missed.
- **Reviewability risk**: binary `.gmo` is hard to diff/audit directly; source-of-truth should be `.po`.
- **Critical UX risk**: mistranslation of destructive-operation prompts/warnings could mislead operators during fs repair.

**Study notes**
- Treat this file as build artifact; investigate/modify corresponding `uk.po` for meaningful review.
- Validate with `msgfmt --check-format` and locale smoke tests for key commands (`e2fsck`, `mke2fs`, `tune2fs`).
- Prioritize auditing high-severity prompts (mounted-FS warnings, journal recovery, destructive confirmations).

