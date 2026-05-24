# Research: sources/base-system/gawk/po/he-visual.po

Source group: `group-002150-9d2efdb87b19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/po/he-visual.po`

### Purpose
- Hebrew gettext catalog for GNU Awk (`gawk`), using a “visual-order” Hebrew representation for many RTL strings.
- Maps `msgid` (English runtime messages) to `msgstr` (Hebrew translations) for parser, runtime, debugger, extensions, I/O, and CLI help text.

### Important symbols/configuration
- PO header metadata is present and current-ish for this catalog:
  - `Project-Id-Version: gawk 5.2.60`
  - `Language: he`
  - `Plural-Forms: nplurals=4; ...`
  - `PO-Revision-Date: 2026-01-08`
- Uses many positional format placeholders (`%1$s`, `%2$d`, `%.*s`) to preserve argument order in RTL translation.
- Contains numerous `#, c-format` entries, so format-string compatibility is critical.
- Includes translator comments and references to many source files (`awkgram.y`, `builtin.c`, `debug.c`, `io.c`, etc.).

### Dependencies
- Consumed by GNU gettext tooling (`msgfmt`) to generate binary catalogs (`.gmo`/`.mo`).
- Tightly coupled to gawk source message keys (`msgid`) across core and extension modules.

### Integration role
- Provides localized user-facing diagnostics and help output when Hebrew locale is active.
- Broad coverage across subsystems means this file directly impacts UX for errors, warnings, and debugger interaction.

### Risks
- RTL + format placeholders: easy to break if placeholder indexes/types drift from source.
- Some entries appear untranslated/empty or inconsistent in the provided content, which can cause fallback to English or mixed-language output.
- “Visual-order” Hebrew can be harder to maintain and review versus logical-order text, especially for punctuation/quotes/backticks.
- Fuzzy/legacy artifacts (seen in surrounding corpus) may leak into release if not validated.

### Study notes
- Validate with `msgfmt --check-format` and a runtime smoke test under Hebrew locale.
- Pay special attention to:
  - `%`-format specifiers and positional indices.
  - Debugger command/help strings (high density, multiline, punctuation-sensitive).
  - Security/sandbox/persistent-memory warnings where wording precision matters.

---

## FILE: `sources/base-system/gawk/po/he.gmo`

### Purpose
- Compiled binary gettext catalog for Hebrew, generated from PO sources (likely `he.po`/`he-visual.po` workflow).
- Runtime artifact loaded by gettext at execution time for fast lookup.

### Important symbols/configuration
- Binary structure contains:
  - Message index tables and string blobs.
  - Embedded metadata block mirroring PO header fields (project version, plural forms, translator/team, charset UTF-8).
  - English `msgid` and Hebrew `msgstr` pairs.
- Includes many of the same runtime/debug/help messages visible in the PO text.

### Dependencies
- Produced by gettext compiler (`msgfmt`).
- Consumed by gawk via libc/gettext locale resolution (`LC_MESSAGES`, locale path setup).

### Integration role
- Deployment-ready localization asset; this is what shipped binaries actually use.
- Acts as the final translation snapshot at build/package time.

### Risks
- Binary is not human-reviewable; source-of-truth must stay in PO and regenerate deterministically.
- If stale relative to PO, runtime output can diverge from reviewed translations.
- Any PO formatting error that slips through can become a runtime localization defect here.

### Study notes
- Treat as generated artifact; review diffs via PO source first.
- For verification: regenerate from PO in a clean environment and compare checksums/size or perform message spot checks at runtime.

