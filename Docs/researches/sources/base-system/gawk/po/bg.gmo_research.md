# Research: sources/base-system/gawk/po/bg.gmo

Source group: `group-002143-155228a7e8ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/po/bg.gmo`

- **Purpose**
  - Compiled GNU gettext catalog (`.gmo`/MO) for **Bulgarian (`bg`)** localization of `gawk`.
  - Provides translated UI/runtime text for help output, debugger commands, warnings, errors, and diagnostics.

- **Important symbols / configuration**
  - Embedded catalog metadata shows:
    - `Project-Id-Version: gawk 5.3.66`
    - `PO-Revision-Date: 2026-02-12 13:19+0200`
    - `Language: bg`
    - `Content-Type: text/plain; charset=UTF-8`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Message set includes:
    - CLI options (`--help`, `--posix`, `--sandbox`, etc.)
    - Debugger command help (`break`, `next`, `watch`, `backtrace`, etc.)
    - Core parser/runtime failures (regex errors, I/O errors, argument/type errors, sandbox restrictions, extension loading errors).
  - Heavy use of format placeholders (`%s`, `%d`, `%ld`, `%.*s`, `%Rg`, etc.) that must remain format-compatible with source strings.

- **Dependencies**
  - Runtime dependency on `gettext`/`libintl` message lookup in `gawk`.
  - Build-time dependency on PO→MO compilation (`msgfmt`) from corresponding source PO content.
  - Coupled to gawk source msgids; msgid changes require catalog update/recompile.

- **Integration role**
  - Installed as part of gawk locale assets in base system packaging.
  - Activated when process locale resolves to Bulgarian (e.g., `LANG=bg_*`), replacing default English strings.

- **Risks**
  - Binary artifact is hard to review manually; semantic diffs are poor.
  - Placeholder mismatch risk can cause malformed output or runtime format issues.
  - Staleness risk: new/changed upstream msgids may leave untranslated/fuzzy entries.
  - Encoding/locale edge cases (UTF-8 correctness, terminal rendering) can affect readability.

- **Study notes**
  - Treat `.gmo` as generated output; prefer editing/reviewing corresponding `.po` source.
  - For auditing: use `msgunfmt` to inspect entries and `msgfmt --check-format` to validate placeholders.
  - For version drift checks: compare msgid coverage against current gawk POT/template before release.

