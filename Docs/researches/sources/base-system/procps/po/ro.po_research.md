# Research: sources/base-system/procps/po/ro.po

Source group: `group-004380-d791399f47ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/procps/po/ro.po`

**Purpose**
- Romanian GNU gettext catalog for `procps-ng` user-facing text (help, errors, UI labels) across many tools (`free`, `ps`, `top`, `vmstat`, `watch`, `sysctl`, etc.).
- Captures translator notes and historical update log, including version sync up to `procps-ng 4.0.6rc1`.

**Important symbols/configuration**
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ro`, `X-Generator`.
- Plural logic is explicitly configured via `Plural-Forms: nplurals=3; ...`; this is critical for correct plural selection in Romanian.
- Uses gettext markers and constraints:
  - `#, c-format` / `#, no-c-format` for format-string handling.
  - Source references `#: src/...` map each string back to code locations.
  - Obsolete entries are kept as `#~ msgid/msgstr`.
- Several strings are behavior-sensitive (not just cosmetic), especially in `ps` help tokens (`help`, `simple`, `list`, abbreviations), where comments warn translation can change CLI parsing behavior.
- `top` contains special runtime markup (`~1`..`~8`) and strict terminal-layout constraints (80x24, line-wrap and final-line newline rules).

**Dependencies**
- Depends on gettext PO workflow (`msgid`/`msgstr`, plural formulas, format checks).
- Tightly coupled to upstream `procps-ng` source string keys and option syntax.
- Runtime dependency is locale loading by procps binaries; translation quality depends on terminal width/UI geometry for TUI tools (`top`, `slabtop`, `w`).

**Integration role**
- Acts as the Romanian localization layer consumed at runtime when locale is `ro`.
- Centralizes text for multiple executables in one catalog, so a single translation update affects broad CLI/TUI behavior and UX.
- Provides localized diagnostics and help while preserving command semantics where required.

**Risks**
- Format-string mismatch risk (`%s`, `%d`, positional formats) can cause runtime errors or broken output.
- Layout-sensitive strings (column headers/help screens) can truncate or corrupt display if translated too long.
- Translating behavior-coupled tokens may break command recognition/help routing.
- Inconsistent terminology/typos can reduce clarity; translator comments show ongoing tradeoffs between literal translation vs alignment constraints.
- Upstream drift risk: new/changed `msgid` in future procps versions can leave partial/stale coverage.

**Study notes**
- Treat translator comments as operational guidance, not just annotation; many explain why some English tokens remain untranslated.
- Prioritize validating:
  - `msgfmt --check-format`-style format safety.
  - Width-sensitive `top`/`ps`/table headers under realistic terminal sizes.
  - Behavior-sensitive keywords in `ps` help paths.
- Review obsolete `#~` entries only as historical context; they are not active runtime strings.

