# Research: sources/base-system/e2fsprogs/po/fi.po

Source group: `group-001558-19e684e33449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/po/fi.po`

- **Purpose**
  - Finnish (`fi`) gettext catalog for `e2fsprogs` user-facing output (errors, warnings, prompts, usage text) across `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, and related tools.

- **Important symbols / configuration**
  - PO header defines locale behavior and metadata:
    - `Language: fi`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `POT-Creation-Date: 2018-08-18`, `PO-Revision-Date: 2016-05-26` (translation older than template).
  - Heavy use of format-sensitive entries:
    - `#, c-format` strings with `%` placeholders.
    - e2fsck-specific `@` token expansion system (`@i`, `@b`, etc.) documented in translator comments.
    - Special `%D*`, `%I*`, `%B` dynamic expansions described in-file; these must remain structurally valid.
  - Contains mixed states: translated, empty `msgstr ""` (untranslated), and `#, fuzzy` (needs review).
  - Includes obsolete translations (`#~ msgid/msgstr`) kept for history, not active.

- **Dependencies**
  - Depends on gettext toolchain (`po` -> compiled `.mo`) and runtime locale loading.
  - Message keys are tied to source locations in many modules (`e2fsck/*.c`, `misc/*.c`, `resize/*.c`, `lib/*`), so upstream msgid drift impacts coverage.

- **Integration role**
  - Loaded at runtime when Finnish locale is active; untranslated/fuzzy entries fall back to English.
  - Directly affects operator UX during filesystem repair/creation flows where messages are safety-critical.

- **Risks**
  - **Placeholder integrity risk:** incorrect `%`/`@` token handling can produce broken or misleading diagnostics.
  - **Coverage risk:** many untranslated/fuzzy entries cause mixed-language output in critical workflows.
  - **Staleness risk:** PO revision predates POT; likely missing newer msgids and semantics.

- **Study notes**
  - Treat this file as **format-contract sensitive**, not plain prose.
  - When updating translations, verify:
    - `c-format` placeholders exactly match msgid.
    - `@` shorthand remains compatible with e2fsck expansion logic.
    - plural blocks keep exactly two forms for Finnish.
  - Prioritize high-impact strings first: mount/use warnings, corruption/journal recovery, destructive-action prompts.

