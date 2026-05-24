# Research: sources/security/gnupg/common/ChangeLog-2011.include

Source group: `group-026431-5ee79d609c90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/common/ChangeLog-2011`
- **Purpose:** Historical maintenance log for `common/` (2001–2011 entries), ending with policy switch to Git commit logs on **2011-12-01**.
- **Important symbols/configuration:** Records introduction/refactors of major subsystems: `estream`, `dotlock`, `http`, `exechelp`, `asshelp`, `audit`, `status`, `session-env`, `userids`, `openpgp-oid`, platform macros (`HAVE_W32*`, `USE_DNS_*`, `WITHOUT_GNU_PTH`), and many `GNUPG_MODULE_NAME_*` constants.
- **Dependencies surfaced:** Strong coupling to `libgpg-error`, `libassuan`, `libgcrypt`, `ksba`, optional Pth/NPth, and Windows portability shims.
- **Integration role:** Serves as provenance map for why APIs look the way they do (e.g., estream migration, Assuan autostart behavior, platform splits).
- **Risks:** Not authoritative after 2011-12-01; using it as current behavior source can mislead.
- **Study notes:** Use this as change archaeology; verify current semantics in code + Git history.

## `sources/security/gnupg/common/ChangeLog-2011.include`
- **Purpose:** Preserved changelog from former `../include` directory (moved here after include-dir removal in 2014).
- **Important symbols/configuration:** Tracks API-level constants/types in legacy headers (`cipher.h`, `types.h`, `keyserver.h`, `util.h`, `http.h`, `mpi.h`), including algorithm IDs and protocol/error constants.
- **Dependencies surfaced:** Tight mapping to `libgcrypt` capabilities and historical keyserver/header API compatibility.
- **Integration role:** Explains why some public constants/macros have current numeric values and compatibility aliases.
- **Risks:** Header set referenced here is partially retired/moved; treat as legacy compatibility context only.
- **Study notes:** Useful when reconciling old patches/docs that reference `include/` symbols.

## `sources/security/gnupg/common/ChangeLog.jnlib`
- **Purpose:** History of JNLIB and its merge into `common/` (notably on **2010-03-10**).
- **Important symbols/configuration:** Migration of `argparse`, `logging`, `stringhelp`, `dotlock`, W32 helpers; LGPL relicensing and portability paths.
- **Dependencies surfaced:** Repeated W32/W32CE and locale/UTF-8 infrastructure changes; interaction with `gpg-error`.
- **Integration role:** Documents origin of many low-level helper files now living in `common/`.
- **Risks:** Historical path/name references (`README.jnlib`, older files) can be stale.
- **Study notes:** Good for understanding legacy behavior in `stringhelp/logging/dotlock` APIs.

## `sources/security/gnupg/common/Makefile.am`
- **Purpose:** Build/test manifest for the `common` subsystem and generated headers.
- **Important symbols/configuration:** `common_sources`, `with_npth_sources` vs `without_npth_sources`, `libcommon.a`, `libcommonpth.a`, `libsimple-pwquery.a`, `module_tests`, `MAINTAINER_MODE` generation of `audit-events.h` and `status-codes.h`.
- **Dependencies surfaced:** `LIBGCRYPT`, `LIBASSUAN`, `KSBA`, `GPG_ERROR`, `LIBINTL`, `LIBICONV`, `NETLIBS`; conditional W32 and NPTH paths.
- **Integration role:** Central composition point controlling which helper modules and tests are included per platform/mode.
- **Risks:** Duplicated entries (e.g., `strlist.c/.h` appears twice), maintainer-only generation rules may confuse non-maintainer builds.
- **Study notes:** Validate any source/test addition here first; generated headers depend on AWK scripts and maintainer mode.

## `sources/security/gnupg/common/README`
- **Purpose:** Minimal directory-level statement: shared functionality for all GnuPG modules.
- **Important symbols/configuration:** None.
- **Dependencies surfaced:** None directly.
- **Integration role:** Conceptual marker only.
- **Risks:** Too terse to guide architecture.
- **Study notes:** Real design details are in code and build files, not this README.

## `sources/security/gnupg/common/agent-opt.c`
- **Purpose:** String↔enum conversion helpers for agent-related options.
- **Important symbols/configuration:** `parse_pinentry_mode`, `str_pinentry_mode`, `parse_request_origin`, `str_request_origin`; supported literals (`ask/default/cancel/error/loopback`, `none/local/remote/browser`).
- **Dependencies surfaced:** `shareddefs.h` enum values (`pinentry_mode_t`, `request_origin_t`).
- **Integration role:** Normalizes command/config parsing across modules needing these options.
- **Risks:** String tables are manual; new enum values require synchronized updates or parsing gaps appear.
- **Study notes:** Low-complexity but correctness-critical for CLI/config interoperability.

## `sources/security/gnupg/common/all-tests.scm`
- **Purpose:** Scheme-side test manifest export for `common` binaries.
- **Important symbols/configuration:** `all-tests` export; hardcoded test list because parser can’t parse this `Makefile.am`; Win32-specific branch (`t-w32-reg`, `t-w32-cmdline`) vs non-Win32 (`t-exechelp`, `t-exectool`).
- **Dependencies surfaced:** Environment vars `EXEEXT`, `objdir`; test framework functions `test::binary`, `path-join`.
- **Integration role:** Bridges build outputs to higher-level test runner.
- **Risks:** Hardcoded list can drift from `Makefile.am`.
- **Study notes:** Keep synchronized with `module_tests` in build system.

## `sources/security/gnupg/common/asshelp.c`
- **Purpose:** Assuan connection/bootstrap helpers for agent, dirmngr, keyboxd; logging and environment propagation.
- **Important symbols/configuration:** `setup_libassuan_logging`, `set_libassuan_log_cats`, `send_pinentry_environment`, `start_new_service` and wrappers (`start_new_gpg_agent`, `start_new_dirmngr`, `start_new_keyboxd`), `wait_for_sock`, Windows `w32_ack_to_frontend`; constants `SECS_TO_WAIT_*`, `ASSHELP_FLAG_AUTOSTART`.
- **Dependencies surfaced:** `assuan`, process spawning (`gpgrt_process_spawn`), dotlock synchronization, `session-env`, locale handling (`setlocale`), module name/socket helpers from `util/sysutils`.
- **Integration role:** Core startup path used by frontends/engines to reach daemon services reliably.
- **Risks:** Concurrency/locking sensitivity (spawn sentinel locking), startup timeout tuning, platform divergence (Windows special ACK/pipe behavior), restricted-agent edge case handling.
- **Study notes:** Critical file for daemon autostart/debug issues and environment passing bugs.

## `sources/security/gnupg/common/asshelp.h`
- **Purpose:** Public interface for Assuan helpers in `asshelp.c` and `asshelp2.c`.
- **Important symbols/configuration:** `ASSHELP_FLAG_AUTOSTART`; startup APIs; version-mismatch warning API; status printing helpers (`status_printf`, `print_assuan_status*`); optional `w32_ack_to_frontend`.
- **Dependencies surfaced:** `assuan.h`, `gpg-error.h`, `session-env.h`, `util.h`.
- **Integration role:** Shared contract for agent/dirmngr/keyboxd client logic and status-line emission.
- **Risks:** Varargs APIs require strict caller discipline; mismatch between `ctrl_t` and context mapping can silently suppress status output.
- **Study notes:** Read alongside `asshelp.c`/`asshelp2.c` to understand split responsibilities.

## `sources/security/gnupg/common/asshelp2.c`
- **Purpose:** Additional Assuan status-line formatting/writing helpers.
- **Important symbols/configuration:** `set_assuan_context_func`, `vprint_assuan_status`, `print_assuan_status`, `vprint_assuan_status_strings`, `status_printf`, `status_no_printf`.
- **Dependencies surfaced:** `assuan_write_status`, `gpgrt_vasprintf`, status keyword mapping via `get_status_string`.
- **Integration role:** Central utility for consistent status output from modules that only hold `ctrl_t`.
- **Risks:** Fixed local buffer (`char buf[950]`) for joined status strings truncates silently; newline/carriage-return escaping only for string-list variant.
- **Study notes:** Useful when investigating malformed/partial status lines in frontend integrations.

## `sources/security/gnupg/common/audit.c`
- **Purpose:** Implements audit context, event logging, and formatted report generation (text/HTML).
- **Important symbols/configuration:** `audit_ctx_s`, `log_item_s`, `audit_log*` family, `audit_print_result`, per-operation processors (`proc_type_encrypt/sign/decrypt/verify`), helper-tag mechanism.
- **Dependencies surfaced:** `audit-events.h` generated table lookup, `ksba` cert APIs, `gcrypt` algo mapping, i18n, estream output.
- **Integration role:** Converts low-level event stream into human-readable compliance/diagnostic report.
- **Risks:** Memory growth via linear log accumulation; HTML output uses simple escaping and legacy formatting; correctness depends on event ordering conventions from callers.
- **Study notes:** Event sequencing in producers is as important as this renderer; check `audit.h` enums and generated tables together.

## `sources/security/gnupg/common/audit.h`
- **Purpose:** Defines audit subsystem types/events and API.
- **Important symbols/configuration:** `audit_type_t`, extensive `audit_event_t` enum (with payload semantics in comments), and logging/report function prototypes.
- **Dependencies surfaced:** `ksba.h` for certificate-carrying events.
- **Integration role:** Event taxonomy contract between crypto operations and audit renderer.
- **Risks:** Enum/comment contract is strict; adding/reordering events can break generated `audit-events.h` expectations.
- **Study notes:** Use comments as payload schema (`err`, `int`, `string`, `cert`) when instrumenting new audit points.

## `sources/security/gnupg/common/call-gpg.c`
- **Purpose:** Runs `gpg --server` via Assuan and streams data for encrypt/decrypt operations.
- **Important symbols/configuration:** `start_gpg`, `_gpg_encrypt`, `_gpg_decrypt`, public wrappers `gpg_encrypt_blob/stream`, `gpg_decrypt_blob/stream`; NPTH-based reader/writer threads over pipes.
- **Dependencies surfaced:** `assuan_pipe_connect`, `npth`, `exechelp` pipe creation, `membuf`, estream I/O, module-path resolution (`gnupg_module_name`).
- **Integration role:** Adapter layer for components that need in-process orchestration of external `gpg` engine.
- **Risks:** Thread lifecycle handling uses opaque `npth_t` zeroing checks; potential cleanup fragility on partial failures; pipe/thread synchronization and EINTR handling are critical.
- **Study notes:** High-value file for deadlock/hang diagnosis in streaming encryption/decryption paths.

## `sources/security/gnupg/common/call-gpg.h`
- **Purpose:** API declarations for `call-gpg.c`.
- **Important symbols/configuration:** Blob/stream encrypt-decrypt function signatures with `ctrl_t`, `strlist_t`, and estream/memory outputs.
- **Dependencies surfaced:** `gpg-error`, `fwddecl.h`, `strlist.h`.
- **Integration role:** Stable interface consumed by modules that delegate crypto operations to server-mode `gpg`.
- **Risks:** Ownership/lifetime of returned buffers and stream semantics are implicit from implementation, not documented here.
- **Study notes:** Pair with `call-gpg.c` for contract details (especially memory ownership and error behavior).

## `sources/security/gnupg/common/ccparray.c`
- **Purpose:** Small dynamic array builder for `const char*` vectors (typically argv-like lists).
- **Important symbols/configuration:** `ccparray_init`, `ccparray_put`, `ccparray_get`; deferred out-of-memory reporting via `out_of_core`.
- **Dependencies surfaced:** `util.h` alloc/error helpers (`xtrycalloc`, `xfree`, `gpg_err_set_errno`).
- **Integration role:** Simplifies incremental argument list assembly without repetitive realloc/error checks.
- **Risks:** Stores pointers only (no string duplication); caller must ensure pointee lifetime. After `ccparray_get`, object is intentionally invalid for reuse.
- **Study notes:** Good utility for command construction, but ownership rules must be explicit at call site.

## `sources/security/gnupg/common/ccparray.h`
- **Purpose:** Public struct and prototypes for `ccparray`.
- **Important symbols/configuration:** `ccparray_t` internal fields exposed only for stack allocation convenience; function prototypes.
- **Dependencies surfaced:** Requires `size_t` context from includers.
- **Integration role:** Lightweight API surface for pointer-array accumulation.
- **Risks:** Exposed internals can tempt misuse/direct mutation.
- **Study notes:** Treat struct as opaque in practice despite visible fields.

## `sources/security/gnupg/common/common-defs.h`
- **Purpose:** Internal common-private declarations and portability shims.
- **Important symbols/configuration:** fallback `getenv` macro when absent; `tty_private_set_rl_hooks` prototype.
- **Dependencies surfaced:** Relies on readline hook types (`rl_completion_func_t`) via indirect includes.
- **Integration role:** Shared private glue for `common/` internals, especially tty/readline wiring.
- **Risks:** Global macro replacement of `getenv` can hide environment-dependent behavior on constrained platforms.
- **Study notes:** Include-order sensitivity matters because this header introduces compatibility macro behavior.

## `sources/security/gnupg/common/comopt.c`
- **Purpose:** Parses shared `common.conf` options used across GnuPG components.
- **Important symbols/configuration:** global `comopt`; parser table `opts`; `parse_comopt` handling of `log-file`, `use-keyboxd`, `no-autostart`, `keyboxd-program`; parser flags include system and user config.
- **Dependencies surfaced:** `gpgrt_argparser`, i18n logging, module naming (`gnupg_module_name`) for logfile suffixing.
- **Integration role:** Centralizes cross-component config policy and avoids duplicate option parsing logic.
- **Risks:** Global mutable state (`comopt`) is not thread-safe; unsupported keys degrade with warning and generic error.
- **Study notes:** Important when debugging config precedence and daemon startup behavior impacted by `common.conf`.

## `sources/security/gnupg/common/comopt.h`
- **Purpose:** Defines shared options struct and parse entrypoint for `common.conf`.
- **Important symbols/configuration:** `struct gnupg_comopt_s` (`logfile`, `use_keyboxd`, `no_autostart`, `keyboxd_program`), `extern comopt`, `parse_comopt`.
- **Dependencies surfaced:** pulls `util.h` types via relative include.
- **Integration role:** Public contract for modules to consume parsed shared options.
- **Risks:** Consumers rely on global state lifecycle; must call `parse_comopt` before use.
- **Study notes:** Keep option additions synchronized between `comopt.h` struct, `comopt.c` parser table, and user docs.

