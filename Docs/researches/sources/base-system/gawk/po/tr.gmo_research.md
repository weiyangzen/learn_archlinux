# Research: sources/base-system/gawk/po/tr.gmo

Source group: `group-002163-fa851a439c2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/sv.po`

- **Purpose**
  - Swedish gettext PO catalog for gawk user-facing text: parser/runtime errors, warnings, debugger UI/help, option usage, extension/sandbox diagnostics.

- **Important symbols/configuration**
  - Standard PO header fields are present and informative:
    - `Project-Id-Version: gawk 5.3.65`
    - `POT-Creation-Date: 2026-02-22`
    - `PO-Revision-Date: 2026-01-24`
    - `Language: sv`, translator/team metadata.
  - Heavy use of `#, c-format` entries, so `%s/%d/%ld/%.*s` placeholder integrity is critical.
  - Source references span many modules (`awkgram.y`, `builtin.c`, `debug.c`, `io.c`, `main.c`, `mpfr.c`, etc.), showing near-complete UX coverage.
  - Contains `#, fuzzy` markers (e.g., `warning: sysctl/procctl`) indicating entries needing translator confirmation.

- **Dependencies**
  - GNU gettext toolchain and runtime locale loading.
  - Tight coupling to gawk message IDs from source and `.pot` templates.

- **Integration role**
  - Loaded when Swedish locale is active, replacing English diagnostics/help text across CLI runtime and debugger flows.

- **Risks**
  - Fuzzy/unreviewed entries may ship incorrect or outdated translations.
  - Any format-specifier mismatch can cause runtime formatting issues.
  - Version drift with upstream msgids can leave untranslated fallbacks.

- **Study notes**
  - Prioritize QA on `c-format` entries and fuzzy strings.
  - Diff against newest POT to spot missing/obsolete messages quickly.
  - Review consistency of terminology for arrays/scalars/debugger terms.

---

## FILE: `sources/base-system/gawk/po/tr.gmo`

- **Purpose**
  - Compiled Turkish gettext catalog (`.gmo`/MO binary) for gawk runtime localization.

- **Important symbols/configuration**
  - Binary contains embedded PO metadata and translated string tables.
  - Visible metadata indicates older basis:
    - `Project-Id-Version: gawk 5.1.65`
    - `PO-Revision-Date: 2022-08-23`
    - `Language: tr`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Includes broad message coverage (errors, debugger commands/help, option text, portability/sandbox warnings).

- **Dependencies**
  - Built from `tr.po` via gettext tooling (`msgfmt`), consumed by gettext at runtime.
  - Depends on exact msgid matching in gawk sources.

- **Integration role**
  - Runtime locale artifact for Turkish; non-editable source-of-truth is the PO file, not this binary.

- **Risks**
  - Apparent version lag vs newer catalogs (e.g., 5.3.x) can cause missing translations and English fallback.
  - Binary artifacts are hard to review in VCS; accidental stale/regenerated mismatch is common.

- **Study notes**
  - For analysis/editing, use `tr.po` or decompile with `msgunfmt`.
  - Validate freshness against current POT and regenerate `.gmo` in release flow.

