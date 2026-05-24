# Research: sources/base-system/e2fsprogs/po/da.po

Source group: `group-001552-5e177b5d5070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/da.po`

- **Purpose**
  - Danish (`Language: da`) gettext catalog for `e2fsprogs`, translating user-facing messages across `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `badblocks`, `e2image`, `uuidd`, and related libs.
  - Includes both normal CLI text and highly structured fsck diagnostics.

- **Important symbols/configuration**
  - PO header metadata: project/version, translator/team, charset UTF-8, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Special e2fsck translation mechanics are documented in-file:
    - `@`-expansion tokens (e.g., `@i`, `@b`, `@S`) from `e2fsck/message.c`.
    - `%` runtime substitutions (e.g., `%i`, `%b`, `%IM`, `%Dn`) from `e2fsck/problem.c`.
  - Many entries are `#, c-format`, so format placeholders must remain valid and compatible.
  - Contains plural entries (`msgid_plural` / `msgstr[0|1]`) and many source references (`#:`).

- **Dependencies**
  - GNU gettext tooling (`msgfmt`, `xgettext`, merge/update flow).
  - Message keys from multiple upstream C files under `e2fsck/`, `misc/`, `resize/`, `lib/ext2fs/`, `lib/support/`.

- **Integration role**
  - Loaded at runtime by e2fsprogs i18n to present Danish diagnostics, prompts, warnings, and recovery guidance.
  - Critical for operational safety because many messages drive destructive/repair decisions.

- **Risks observed**
  - Multiple untranslated entries (`msgstr ""`) remain, causing English fallback and inconsistent UX.
  - One fuzzy marker appears (`#, fuzzy` for ext2 library version string), indicating uncertain translation state.
  - High placeholder-risk surface: mistranslating/removing `@` or `%` tokens can break message rendering or clarity.
  - Some visible typos/inconsistencies in Danish strings suggest potential quality drift in safety-critical messages.

- **Study notes**
  - If validating this file, prioritize automated checks: `msgfmt --check-format` and placeholder/token audits for `@`/`%`.
  - Focus manual review on `e2fsck/problem.c`-sourced entries first; they are the most semantically dense and operationally sensitive.
  - Track untranslated/fuzzy entries as a dedicated backlog to improve completeness and reduce mixed-language output.

