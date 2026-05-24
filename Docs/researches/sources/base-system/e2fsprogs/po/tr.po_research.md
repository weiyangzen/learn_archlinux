# Research: sources/base-system/e2fsprogs/po/tr.po

Source group: `group-001573-b1f5fbcdeb0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/tr.po`

- **Purpose**: Turkish gettext catalog for `e2fsprogs` user-facing messages across `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `badblocks`, `dumpe2fs`, `e2image`, `uuidd`, and related libs (`lib/ext2fs`, `lib/support`).
- **Important symbols/configuration**:
  - PO header defines locale and plural logic: `Language: tr`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Strong reliance on **format placeholders** (`%u`, `%llu`, `%s`, positional `%1$...`) and e2fsck-specific **macro expansion tokens** (`@i`, `@b`, etc.).
  - Translator guidance at top is critical: explains dual expansion model in `problem.c` (`@`-expansion + dynamic `%`-expansion table).
  - Contains many `#, fuzzy` entries and several empty `msgstr ""` entries (e.g., some quota/extent/project-related terms).
- **Dependencies**:
  - Gettext toolchain and runtime i18n support in e2fsprogs.
  - Tight coupling to upstream source message IDs referenced by file:line comments (e.g., `e2fsck/problem.c`, `misc/mke2fs.c`).
- **Integration role**:
  - Provides localized diagnostics, prompts, usage/help text, and recovery guidance for filesystem repair/creation tools.
  - Especially important for interactive `e2fsck` flows where user choices affect disk repair actions.
- **Risks / quality concerns**:
  - **Staleness**: `PO-Revision-Date` is 2013 while `POT-Creation-Date` is 2018, so newer features/messages are only partially translated.
  - **Coverage gaps**: fuzzy/untranslated strings can produce mixed Turkish/English UX.
  - **Safety risk**: incorrect placeholder handling or mistranslation in repair prompts could mislead users during destructive operations.
  - **Token fragility**: incorrect handling of `@` and `%` expansions can break semantic output or formatting.
- **Study notes**:
  - Prioritize auditing `fuzzy` and empty `msgstr` entries, especially in `e2fsck/problem.c` and modern ext4 feature messages (quota, extents, checksums, MMP, inline data, 64-bit).
  - Validate with `msgfmt --check --check-format` and placeholder-diff checks against upstream POT.
  - Review consistency of core filesystem terms (inode, block, journal, quota, extent) and command-help option text for current CLI flags.

