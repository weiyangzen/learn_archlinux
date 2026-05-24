# Research: sources/base-system/linux-pam/modules/pam_tty_audit/pam_tty_audit.8.xml

Source group: `group-003755-bcb8c08d81ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_tty_audit/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content from the manpage source (`pam_tty_audit.8.xml`) via XInclude.
- **Important symbols/config**: XInclude `xpointer(id(...))` pulls `name`, `description`, `options`, `notes`, `examples`, `author` sections.
- **Dependencies**: Requires `pam_tty_audit.8.xml` IDs to stay stable; depends on DocBook/XInclude tooling in build.
- **Integration role**: Keeps README and manpage content single-sourced to reduce drift.
- **Risks**: Any XML ID rename in manpage breaks inclusion and README generation.
- **Study notes**: README content is intentionally not independent; edits should usually happen in `pam_tty_audit.8.xml`.

### `sources/base-system/linux-pam/modules/pam_tty_audit/meson.build`
- **Purpose**: Generic per-module Meson recipe reused by many PAM modules; builds shared module, docs, manpages, tests, and module-specific extras.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives conditional logic.
  - For `pam_tty_audit`: gated by `HAVE_STRUCT_AUDIT_TTY_STATUS`; `subdir_done()` skips build if missing.
  - Shared module export control via `module.map` and `-Wl,--version-script=...`.
  - README pipeline: `README.xml -> README.html -> module.txt`.
  - Test hooks: `test('dlopen ' + module, ...)` and optional retval tests.
- **Dependencies**: `libpam_internal_dep`, `libpam_dep`, XML tools (`xmllint`, `xsltproc`), man/doc stylesheets, linker version-script support.
- **Integration role**: Central build orchestration for `pam_tty_audit.so`, installed docs/manpage, and smoke tests.
- **Risks**: Feature-gate macros can silently omit module on some systems; doc build failures can come from toolchain/XML validation rather than C code.
- **Study notes**: Read this as a framework file; only a small conditional branch is specific to `pam_tty_audit`.

### `sources/base-system/linux-pam/modules/pam_tty_audit/module.map`
- **Purpose**: Linker version script controlling exported symbols.
- **Important symbols/config**: Exports only `pam_sm_open_session` and `pam_sm_close_session`; hides all others via `local: *;`.
- **Dependencies**: Used by Meson `link_args` for shared module creation.
- **Integration role**: Enforces PAM plugin ABI surface and prevents unintended symbol leakage.
- **Risks**: Missing an entry here would make required PAM entry points unavailable at runtime.
- **Study notes**: Keep in sync with implemented PAM service functions.

### `sources/base-system/linux-pam/modules/pam_tty_audit/pam_tty_audit.8.xml`
- **Purpose**: Canonical module documentation (manpage source).
- **Important symbols/config**:
  - Options: `enable=patterns`, `disable=patterns`, `open_only`, `log_passwd`.
  - Pattern grammar includes glob usernames and UID ranges (`min:max`, `min:`, `:max` semantics).
  - Behavior note: TTY audit inheritance and recommendation `disable=*` first for daemons.
- **Dependencies**: References kernel/audit tooling expectations (`aureport --tty`), PAM manpages.
- **Integration role**: Source for both installed manpage and generated README text.
- **Risks**: Security-sensitive semantics (password logging, inherited auditing) are easy to misconfigure.
- **Study notes**: The NOTES section is operationally critical; it explains surprising cross-process/user effects.

### `sources/base-system/linux-pam/modules/pam_tty_audit/pam_tty_audit.c`
- **Purpose**: Session PAM module that reads and modifies kernel TTY audit status through audit netlink, then optionally restores prior state on session close.
- **Important symbols/config**:
  - Entry points: `pam_sm_open_session`, `pam_sm_close_session`.
  - State key: `DATANAME` (`pam_set_data`/`pam_get_data`) stores prior `audit_tty_status`.
  - Netlink helpers: `nl_open`, `nl_send`, `nl_recv`, `nl_recv_ack`.
  - Option parsing: `enable=` / `disable=` with glob+UID-range matching (`parse_uid_range`), `open_only`, optional `log_passwd` guarded by `HAVE_STRUCT_AUDIT_TTY_STATUS_LOG_PASSWD`.
- **Dependencies**: Kernel audit netlink (`NETLINK_AUDIT`, `AUDIT_TTY_GET/SET`), `libaudit` headers, PAM APIs (`pam_ext`, `pam_modutil`), libc networking/syscalls.
- **Integration role**: Implements the behavior documented in manpage; hooks into PAM session open/close lifecycle.
- **Risks**:
  - Requires kernel/audit support; returns `PAM_IGNORE` when protocol unsupported.
  - Parsing edge cases: malformed UID ranges only log debug; no explicit min/max sanity enforcement.
  - `log_passwd` availability depends on build headers/kernel interface.
  - Misordered or broad patterns can enable auditing more widely than intended.
- **Study notes**:
  - Command precedence is argument-order dependent (`enable`/`disable` can override prior opposite matches).
  - `open_only` intentionally skips restoration for non-forking service models (e.g., sudo-like flows).
  - `nl_recv` has custom ack/error handling; worth reviewing if debugging kernel-message mismatches.

### `sources/base-system/linux-pam/modules/pam_tty_audit/tst-pam_tty_audit`
- **Purpose**: Minimal shell smoke test.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_tty_audit.so`.
- **Dependencies**: Relies on shared test helper script and libtool-style `.libs` build layout.
- **Integration role**: Verifies loadability of built module (basic linker/runtime sanity).
- **Risks**: Does not validate functional behavior (option parsing, netlink interaction, restore logic).
- **Study notes**: Treat as ABI/load check only; functional regressions need dedicated session/audit tests.

