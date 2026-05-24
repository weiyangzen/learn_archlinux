# Research: sources/base-system/e2fsprogs/po/sv.gmo

Source group: `group-001572-ab6f6998b172`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/po/sv.gmo`

- **Purpose**: Compiled GNU gettext catalog (`.gmo`) for Swedish (`sv`) translations used by `e2fsprogs` tools (`e2fsck`, `mke2fs`, `tune2fs`, `resize2fs`, etc.).
- **Important symbols/configuration**:
  - Header metadata shows `Project-Id-Version: e2fsprogs 1.47.2-rc1`, Swedish team, UTF-8, plural rule `nplurals=2; plural=(n != 1);`.
  - Contains many `%` format placeholders and `@`-style e2fsck message macros (expanded at runtime in diagnostics).
  - Includes option/help text and high-severity filesystem warnings/errors.
- **Dependencies**:
  - Runtime: `libintl/gettext`, locale env (`LANG`, `LC_MESSAGES`).
  - Build/update path: source `po/sv.po` + `msgfmt` to produce `.gmo`.
- **Integration role**:
  - User-facing localization layer for safety-critical filesystem operations; affects prompts, repair messages, warnings, and usage output.
- **Risks**:
  - Placeholder mismatch (`%s`, `%llu`, etc.) can break output correctness in critical flows.
  - Binary `.gmo` is not review-friendly; direct edits are risky and non-maintainable.
- **Study notes**:
  - Treat as generated artifact; review/edit corresponding `.po`.
  - Swedish catalog appears relatively current and feature-complete for newer ext4/e2fsck features.

---

## `sources/base-system/e2fsprogs/po/tr.gmo`

- **Purpose**: Compiled gettext catalog for Turkish (`tr`) translations for `e2fsprogs` CLI messages.
- **Important symbols/configuration**:
  - Header metadata shows `Project-Id-Version: e2fsprogs 1.42.8`, `PO-Revision-Date: 2013-11-01`, UTF-8, plural rule `n != 1`.
  - Same format-placeholder-heavy diagnostic corpus, but appears notably smaller/older than `sv.gmo`.
- **Dependencies**:
  - Same gettext runtime and locale wiring as other language catalogs.
  - Generated from `po/tr.po` via `msgfmt`.
- **Integration role**:
  - Provides Turkish output for checks/repairs and tool usage text; fallback to English occurs for untranslated keys.
- **Risks**:
  - **Staleness risk**: old translation base (1.42.8) likely misses newer messages/features added in newer e2fsprogs versions.
  - Inconsistent language mix (English/Turkish) can reduce operator clarity during filesystem recovery.
  - Potential formatting/terminology drift from upstream message changes.
- **Study notes**:
  - Prioritize diffing `tr.po` against current POT to quantify missing/fuzzy entries.
  - Validate format-specifier parity and run locale smoke tests on key tools (`e2fsck`, `mke2fs`, `tune2fs`).

