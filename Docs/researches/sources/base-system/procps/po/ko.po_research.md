# Research: sources/base-system/procps/po/ko.po

Source group: `group-004377-e968bdbc7621`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/po/ko.po`

- **Purpose**
  - Korean gettext catalog for `procps-ng` CLI tools (`free`, `ps`, `top`, `vmstat`, `watch`, `w`, `kill`, `pgrep`, `pidof`, `pmap`, `sysctl`, etc.).
  - Maps upstream English `msgid` strings to Korean `msgstr` for runtime UI/help/error output.

- **Important symbols/configuration**
  - Header metadata defines catalog identity and behavior:
    - `Project-Id-Version: procps-ng 4.0.6rc1`
    - `POT-Creation-Date: 2026-01-06`
    - `PO-Revision-Date: 2026-01-12`
    - `Language: ko`, `charset=UTF-8`
    - `Plural-Forms: nplurals=1; plural=0;` (Korean plural rule)
  - `#, c-format` marks format-sensitive entries (`%s`, `%d`, `%lu`, positional args like `%2$s`).
  - Many translator notes impose hard constraints (max width, exact key tokens, no newline on final prompt lines, preserve escape sequences like `~1`…`~8`).

- **Dependencies**
  - Consumed by gettext/libintl pipeline at build/install time (`.po` -> compiled `.mo`).
  - Coupled to source message keys in many procps modules (`src/*.c`, `src/top/top_nls.c`, `src/ps/*.c`, `local/c.h`).

- **Integration role**
  - Acts as the localization boundary between procps code and Korean end users.
  - Includes command help, diagnostics, interactive `top`/`ps` text, and headers/column labels that must align with TUI layouts.

- **Risks / quality concerns**
  - Several strings are behavior-coupled, not just cosmetic (e.g., `ps` help selector keywords/abbreviations; top key labels/escape markup). Incorrect translation can alter parsing/help routing.
  - Width/alignment-sensitive headers can truncate or misalign terminal views.
  - Format-string mismatch risk (`%` placeholders, ordering specifiers).
  - At least one entry is untranslated with empty `msgstr` (`src/top/top_nls.c:408` usage block), likely falling back to English or blank depending on gettext behavior.
  - Contains an obsolete entry (`#~`) which is harmless but indicates churn.

- **Study notes**
  - Treat this file as a **runtime interface contract**, not plain prose.
  - Validate changes with `msgfmt --check` and spot-test interactive commands (`top`, `ps --help`, `watch --help`) for layout and keybinding text correctness.
  - Prioritize translator-note compliance in `top_nls.c`/`ps/help.c` segments, where constraints are strictest.

