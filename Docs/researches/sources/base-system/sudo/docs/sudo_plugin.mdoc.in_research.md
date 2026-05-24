# Research: sources/base-system/sudo/docs/sudo_plugin.mdoc.in

Source group: `group-008240-008ec6508dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/docs/sudo_plugin.man.in`
- **Purpose**: Generated `man(7)`-style reference for the full `sudo_plugin(5)` API. It is the installed/readable manual for plugin authors and operators.
- **Important symbols/configuration**: Documents core ABI structs and macros: `struct policy_plugin`, `struct io_plugin`, `struct audit_plugin`, `struct approval_plugin`, `struct sudoers_group_plugin`, `struct sudo_hook`, `struct sudo_plugin_event`, plus version macros like `SUDO_API_VERSION_*`, `SUDO_HOOK_VERSION`, `GROUP_API_VERSION`.
- **Dependencies**: Depends conceptually on `sudo_plugin.h`, runtime plugin loading via `sudo.conf`, policy semantics in `sudoers`, and OS primitives (`execve`, `fexecve`, `ptrace`, signals, pty, rlimits, PAM/session behaviors).
- **Integration role**: Defines the contract between `sudo` front-end and third-party plugins (open/check/log/close lifecycle, hook/event APIs, error propagation via `errstr`, invocation order since 1.9.0, API changelog through 1.22).
- **Risks**: This file is auto-generated (“Do not edit”); direct edits will be overwritten. API-version-gated fields (`plugin_options`, `errstr`, `event_alloc`, newer settings keys) are crash-prone if plugin authors skip version checks.
- **Study notes**: Treat this as rendered output for packaging/release validation and user docs, not authoring source. Useful for confirming how mdoc content is flattened into classic man macros.

## `sources/base-system/sudo/docs/sudo_plugin.mdoc.in`
- **Purpose**: Canonical source for `sudo_plugin` documentation in `mdoc` format; upstream-maintained, then transformed into `sudo_plugin.man.in`.
- **Important symbols/configuration**: Same API surface as above, but semantically structured with mdoc macros (`.Sh`, `.Ss`, `.Fn`, `.Vt`, `.Dv`, `.Xr`) and template tokens (`@mansectform@`, `@PACKAGE_VERSION@`) resolved at build/configure time.
- **Dependencies**: Build toolchain that converts mdoc to man output; cross-references to `sudo.conf`, `sudoers`, and `sudo` manuals. Serves as human-maintained spec aligned with `sudo_plugin.h`.
- **Integration role**: Single source of truth for plugin ABI behavior, return conventions, and lifecycle ordering across policy/I/O/audit/approval/group plugins; drives generated docs consumed by distros/users.
- **Risks**: Doc drift vs. implementation is possible despite detailed changelog. There are a few textual quality issues in source (e.g., minor grammar/typo artifacts), which can propagate into generated docs unchanged.
- **Study notes**: For repository research, prioritize this file for semantic edits and API history tracking; use `*.man.in` only to verify generation results and packaging-facing formatting.

