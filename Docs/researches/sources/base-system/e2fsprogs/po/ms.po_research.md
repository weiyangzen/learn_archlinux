# Research: sources/base-system/e2fsprogs/po/ms.po

Source group: `group-001566-0edb9383200a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/ms.po`

**Purpose**
- Malay (`ms`) gettext catalog for `e2fsprogs`, translating runtime CLI/help/error strings across `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `badblocks`, `dumpe2fs`, `libext2fs`, and support tools.
- Includes both user-facing UX text and high-severity filesystem corruption/recovery diagnostics.

**Important symbols / configuration**
- Standard PO header metadata is present:
  - `Project-Id-Version: e2fsprogs 1.47.3-rc1`
  - `POT-Creation-Date: 2025-05-28`
  - `PO-Revision-Date: 2026-02-07`
  - `Language: ms`
  - `Plural-Forms: nplurals=1; plural=0;` (Malay single plural form behavior)
- Critical translator notes define two nontrivial formatting systems used by `e2fsck`:
  - `@` macro expansion (e.g., `@i`, `@b`, `@S`) via `e2fsck/message.c` mappings.
  - Dynamic `%` expansion (e.g., `%i`, `%b`, `%Iu`, `%Dn`) handled by e2fsck message machinery, not plain C `printf`.
- Explicit warning in comments: do not use positional format indicators (`%1`, etc.) for these e2fsck problem messages.

**Dependencies**
- GNU gettext PO tooling/workflow (`msgid`/`msgstr`, flags like `#, fuzzy`, plural entries).
- Tight coupling to source locations (`#: file:line`) across many modules.
- Semantic dependency on e2fsck message expansion logic in `e2fsck/message.c` and `print_e2fsck_message()` behavior.

**Integration role**
- Acts as a localization layer loaded at runtime for Malay locale; does not alter control flow but strongly affects operator comprehension during filesystem check/repair.
- Covers both interactive prompts (fix/abort/continue decisions) and automated output/reporting, so translation quality directly impacts operational safety.

**Risks**
- Large number of `#, fuzzy` entries and many empty `msgstr` entries indicate incomplete/uncertain translations.
- Any mismatch or mistranslation of placeholders (`@`/`%` tokens) can produce broken or misleading diagnostics.
- Inconsistent terminology (inode/block/journal/quota/checksum) can confuse incident response during real recovery operations.
- Safety-critical warnings (mount state, corruption severity, irreversible actions) must remain precise; weak translations raise human-error risk.

**Study notes**
- Prioritize auditing fuzzy and empty translations in high-impact paths:
  - `e2fsck/problem.c` prompts/warnings,
  - journal recovery and mount-state warnings,
  - destructive-operation confirmations.
- Validate format integrity with gettext checks (placeholder/macros preserved) before accepting changes.
- Keep terminology glossary consistent for ext filesystem concepts (`inode`, `superblock`, `extent`, `orphan`, `checksum`, `quota`).
- Re-check plural/help output paths even with `nplurals=1` to ensure grammar/readability for summary/stat lines.

