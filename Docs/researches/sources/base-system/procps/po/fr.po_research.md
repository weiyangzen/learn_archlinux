# Research: sources/base-system/procps/po/fr.po

Source group: `group-004375-481e983ca30c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/po/fr.po`

- **Purpose**
  - French gettext catalog for `procps-ng` user-facing strings across many tools (`free`, `kill`, `pgrep/pkill`, `pidof`, `pmap`, `ps`, `top`, `vmstat`, `watch`, `w`, etc.).
  - Provides localized help text, errors, column headers, prompts, and interactive UI strings.

- **Important symbols/configuration**
  - PO header metadata includes:
    - `Project-Id-Version: procps-ng 4.0.6rc1`
    - `Language: fr`, `Content-Type: UTF-8`
    - `Plural-Forms: nplurals=2; plural=(n >= 2);`
    - `POT-Creation-Date: 2026-01-06`, `PO-Revision-Date: 2026-01-07`
  - Extensive translator notes define strict constraints (max widths, fixed-length headers, preserved key tokens, non-translatable control sequences like `~1`..`~8` in `top`).
  - Includes behavior-coupled strings (not just display), especially in `ps` help keyword/abbreviation mappings (e.g., translated `help`, category tokens, short aliases).

- **Dependencies**
  - Depends on GNU gettext toolchain (`msgfmt`, runtime `libintl` loading `.mo` output).
  - Coupled to msgids extracted from C sources referenced by `#:` comments (e.g., `src/ps/*.c`, `src/top/top_nls.c`).
  - Relies on stable format placeholders (`%s`, `%d`, positional `%1$d`, etc.) and escape syntax expected by the code.

- **Integration role**
  - Built into locale message catalogs and loaded when `LANG/LC_MESSAGES=fr*`.
  - Directly affects CLI UX and interactive terminal behavior/legibility for procps utilities.
  - Acts as a compatibility layer between upstream msgids and French runtime output.

- **Risks**
  - Translator preface explicitly flags low quality/incompleteness; this is known translation debt.
  - Some strings are tightly constrained; overflow/wording drift can break table alignment or truncate critical UI text.
  - Behavior-affecting translations (ps help tokens, abbreviated selectors) can alter command parsing/help routing if inconsistent.
  - One visible untranslated entry exists (`src/top/top_nls.c` long usage block has empty `msgstr`), causing fallback to English for that section.
  - Long interactive `top` help blocks include fragile formatting/control markers; accidental edits can break rendering.

- **Study notes**
  - Prioritize validation of:
    - `c-format` placeholder parity/order,
    - key-token strings that affect parsing,
    - width-limited headers used in `top/vmstat/ps`.
  - Run `msgfmt --check-format` and runtime spot checks in French locale for `ps --help`, `top`, `vmstat`, `watch`.
  - Review `#~` obsolete entries only as history; they are not active translations.

