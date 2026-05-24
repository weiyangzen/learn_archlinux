# Research: sources/base-system/sudo/plugins/sudoers/regress/check_symbols/check_symbols.c

Source group: `group-008365-b447a618ebf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/sudo/plugins/sudoers/regress/check_symbols/check_symbols.c](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/regress/check_symbols/check_symbols.c)

- **Purpose**
  - Small regression test utility that loads a sudo plugin shared object and verifies expected exported symbols from a text list.
  - Also checks that a known internal symbol (`user_in_group`) is *not* exported.

- **Important symbols / configuration**
  - `main(int argc, char *argv[])`: core test runner.
  - `usage(void)`: prints `usage: ... [-v] plugin.so symbols_file` and exits failure.
  - `-v` flag is accepted but intentionally ignored.
  - Dynamic loading flags: `SUDO_DSO_LAZY | SUDO_DSO_GLOBAL`.
  - Reads symbol names line-by-line from `symbols_file`; each line is looked up via `sudo_dso_findsym`.
  - Exit code is `errors` (non-zero on failures).

- **Dependencies**
  - C stdlib/stdio/string/limits APIs (`fopen`, `fgets`, `strchr`, etc.).
  - Sudo utility/DSO layers: `sudo_dso_load`, `sudo_dso_findsym`, `sudo_dso_unload`, `sudo_dso_strerror`, `sudo_fatal*_nodebug`, `initprogname`, `getprogname`.

- **Integration role**
  - Part of `sudoers` regression tests (`regress/check_symbols`).
  - Acts as an ABI/export-surface guard for plugin `.so` files: catches missing required exports and accidental exposure of local/private symbols.

- **Risks / edge cases**
  - No filtering for blank/comment lines in symbols file; those lines become lookup attempts.
  - Symbol lines longer than `LINE_MAX` are truncated by `fgets`, potentially causing false failures.
  - Trailing whitespace is not trimmed (only newline removed), so malformed lines can fail lookup.
  - Uses `SUDO_DSO_GLOBAL`; global symbol visibility could mask issues in unusual loader environments.

- **Study notes**
  - Test accounting: `ntests` increments per input line plus one explicit negative test (`user_in_group`).
  - Success rate uses integer math: `(ntests - errors) * 100 / ntests`.
  - Fatal paths (`sudo_fatal*`) abort immediately for load/open failures; regular lookup failures are accumulated and reported.

