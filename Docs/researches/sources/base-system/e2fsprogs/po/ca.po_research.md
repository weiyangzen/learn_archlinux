# Research: sources/base-system/e2fsprogs/po/ca.po

Source group: `group-001549-fac67fdc202f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/po/ca.po`

- **Purpose**
  - Catalan (`ca`) gettext catalog for `e2fsprogs`, localizing user-facing output across `e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, `badblocks`, `dumpe2fs`, `e2image`, `fsck`, `uuidd`, and ext2 library error strings.

- **Important symbols / configuration**
  - Standard PO header fields are present (`Project-Id-Version`, `Language`, `Content-Type`, `Plural-Forms`, generator metadata).
  - `Plural-Forms: nplurals=2; plural=(n != 1);` defines Catalan plural behavior.
  - Heavy use of `#, c-format` entries: translated strings must preserve `%` placeholders.
  - Special e2fsck token systems are documented in comments:
    - `@`-expansion tokens (e.g., `@i`, `@b`) via `e2fsck/message.c`.
    - Dynamic `%` expansions (e.g., `%i`, `%b`, `%Iu`, `%Dn`) used by `problem.c`.
  - Includes `#, fuzzy` markers and several empty `msgstr ""` entries, indicating incomplete/uncertain translations.

- **Dependencies**
  - Depends on gettext tooling and e2fsprogs POT/msgid stability.
  - Coupled to e2fsprogs source string definitions and formatting contracts in referenced C files.
  - Runtime dependency on locale selection (`ca`) for message resolution.

- **Integration role**
  - Provides localized diagnostics, prompts, warnings, usage help, and repair actions in filesystem maintenance workflows.
  - Critical in interactive fsck flows where user confirmation text must remain semantically precise (`yes/no/all`, abort/continue/fix actions).

- **Risks**
  - Placeholder mismatch risk in `c-format` strings can cause malformed output or runtime formatting issues.
  - `fuzzy` and untranslated entries can fall back to English, creating mixed-language UX.
  - Older translation revision metadata vs newer msgids suggests potential staleness and semantic drift.
  - `@`/`%` token-heavy lines are high-risk for translator errors because grammar changes must not break token semantics.

- **Study notes**
  - Prioritize QA on `problem.c` and `message.c` entries first (most token-dense and safety-relevant).
  - Run `msgfmt --check-format` and PO linting to catch format/token issues early.
  - Review all `fuzzy` and empty `msgstr` entries as a focused modernization pass.
  - Keep an explicit glossary for key filesystem terms (`inode`, `extent`, `journal`, `superblock`) to maintain consistency across tools.

