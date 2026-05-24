# Research: sources/input/libxkbcommon/test/data/sync.sh

Source group: `group-022754-aba4218e4e9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/data/.editorconfig`

- **Purpose**: Enforces consistent text formatting for test fixture files under `test/data`.
- **Important configuration**:
  - `charset = utf-8`
  - `end_of_line = lf`
  - `trim_trailing_whitespace = true`
  - `insert_final_newline = true`
  - `indent_style = tab`, `indent_size = 8`
  - `max_line_length = 80`
- **Dependencies**: Editor/IDE support for EditorConfig; no runtime dependency.
- **Integration role**: Keeps copied/committed XKB test data stable and review-friendly, reducing irrelevant diffs.
- **Risks**:
  - Auto-formatters may modify upstream-synced fixtures (tabs/line length), creating noise.
  - `max_line_length` may conflict with literal upstream data if blindly enforced by tooling.
- **Study notes**: For fixture refreshes, confirm formatting tools do not “normalize” semantic data unexpectedly.

## `sources/input/libxkbcommon/test/data/.gitattributes`

- **Purpose**: Forces LF line endings for all files in this subtree.
- **Important configuration**: `* eol=lf`
- **Dependencies**: Git attributes processing.
- **Integration role**: Prevents CRLF/LF drift across platforms, important for parser and fixture determinism.
- **Risks**:
  - If contributors edit files with CRLF defaults, Git will rewrite on checkout/commit; can surprise users.
- **Study notes**: Works well with `.editorconfig` `end_of_line = lf`; together they enforce both editor-time and VCS-time consistency.

## `sources/input/libxkbcommon/test/data/sync.sh`

- **Purpose**: Refreshes local test fixtures by copying selected XKB config and locale files from system directories.
- **Important symbols/configuration**:
  - `XKBCONFIGROOT='/usr/share/X11/xkb'`
  - `XLOCALEDIR='/usr/share/X11/locale'`
  - Safety flags: `set -euo pipefail`
  - Guard: requires running from project root by checking `test/data` exists.
  - Explicit allowlist of copied files across `symbols/`, `keycodes/`, `types/`, `compat/`, `rules/`, and locale metadata.
- **Dependencies**:
  - Host must provide XKB and locale trees at hardcoded paths.
  - Requires `cp` and shell execution environment.
- **Integration role**: Provides reproducible fixture sync for tests that depend on realistic upstream X11 keyboard/compose data.
- **Risks**:
  - **Shebang appears malformed** (`#/bin/sh` instead of `#!/bin/sh`), so direct execution may rely on caller shell behavior.
  - `pipefail` is not POSIX `sh`; may fail on shells like `dash` if invoked strictly as `/bin/sh`.
  - Hardcoded absolute paths reduce portability (nonstandard distro layouts, container images).
  - Fixture content can vary with host package versions, affecting reproducibility across machines/time.
- **Study notes**:
  - Treat this as a fixture import script, not a hermetic generator.
  - When comparing test changes, correlate diffs with host XKB package version and locale data version.

