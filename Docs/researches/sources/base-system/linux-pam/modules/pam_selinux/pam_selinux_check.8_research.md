# Research: sources/base-system/linux-pam/modules/pam_selinux/pam_selinux_check.8

Source group: `group-003747-2035c4b301b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/README.xml`
- **Purpose:** DocBook wrapper that builds a module README by XIncluding selected sections from `pam_selinux.8.xml`.
- **Important symbols/config:** `<xi:include ... xpointer(id("..."))>` pulls `name`, `description`, `options`, `examples`, `author`.
- **Dependencies:** DocBook/XInclude processing at build time (`xsltproc`, `xmllint` in Meson flow).
- **Integration role:** Keeps README content synchronized with the manpage source instead of duplicating prose.
- **Risks:** Fragile to XML ID renames in `pam_selinux.8.xml`; broken IDs will break README generation.
- **Study notes:** Treat this as a projection layer, not authoritative content; canonical text is in the manpage XML.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/meson.build`
- **Purpose:** Generic per-module Meson recipe reused across PAM modules; in this directory it resolves `module == "pam_selinux"`.
- **Important symbols/config (pam_selinux-specific):**
  - Builds shared module from `pam_selinux.c`.
  - Requires `libselinux`; otherwise `subdir_done()` skips build.
  - Adds deps `libselinux` + `libaudit` for `pam_selinux`.
  - Uses `module.map` as linker version script (`-Wl,--version-script=...`).
  - Builds docs (`pam_selinux.8`, README->txt) and helper executable `pam_selinux_check` (not installed).
  - Registers `dlopen` smoke test.
- **Dependencies:** PAM internal/public libs, SELinux libs, optional audit integration, docbook toolchain.
- **Integration role:** Central glue from source to `.so`, docs, helper binary, and minimal tests.
- **Risks:** File mixes logic for many modules; edits can cause cross-module regressions. `pam_selinux_check` is built but not installed, so it is mainly dev/test utility.
- **Study notes:** When debugging build issues, first evaluate resolved `module` path and `libselinux.found()` gate.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/module.map`
- **Purpose:** ELF symbol export policy for `pam_selinux.so`.
- **Important symbols/config:** Exports only `pam_sm_authenticate`, `pam_sm_close_session`, `pam_sm_open_session`, `pam_sm_setcred`; all else local.
- **Dependencies:** Linker version-script support.
- **Integration role:** Enforces PAM ABI surface and hides internal helpers.
- **Risks:** Missing/incorrect exports would make PAM loader fail at runtime.
- **Study notes:** This file is authoritative for externally visible entry points.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/pam_selinux.8.xml`
- **Purpose:** Canonical module documentation for behavior, options, return codes, and stack placement guidance.
- **Important symbols/config:** Options `open`, `close`, `restore`, `nottys`, `debug`, `verbose`, `select_context`, `env_params`, `use_current_range`; env vars `SELINUX_ROLE_REQUESTED`, `SELINUX_LEVEL_REQUESTED`, `SELINUX_USE_CURRENT_RANGE`.
- **Dependencies:** PAM session stack semantics, SELinux context model, `execve`, tty labeling concepts.
- **Integration role:** Defines expected operator usage and ordering constraints in `pam.d`.
- **Risks:** Misordered stack usage (`open`/`close` placement) can disrupt other PAM modules that exec processes.
- **Study notes:** Manpage says module type is session-only; this aligns with implementation (auth exists but intentionally fails).

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/pam_selinux.c`
- **Purpose:** PAM session module that computes, applies, and restores SELinux execution/tty/keyring contexts.
- **Important symbols/config:**
  - `module_data_t` + PAM data key `DATANAME` persist old/new contexts across open/close.
  - Core flow: `pam_sm_open_session` -> `create_context`/`set_context`; `pam_sm_close_session` -> `restore_context`.
  - Context selection paths:
    - default context from SELinux user mapping (`getseuser*`, `get_ordered_context_list_with_level`),
    - interactive override via `config_context(select_context)`,
    - env-driven override via `context_from_env(env_params/use_current_range)`.
  - Applies exec context (`setexeccon`), tty relabel (`setfilecon`), key creation context (`setkeycreatecon` when available).
  - Auditing via `send_audit_message` with libaudit fallback to syslog.
- **Dependencies:** PAM APIs (`pam_get_item`, `pam_set_data`, prompt/info/syslog), libselinux APIs (context parsing/checking/relabeling), optional libaudit, NSS passwd lookup.
- **Integration role:** Security boundary transition at session start/end; interacts with PAM stack ordering and SELinux policy enforcement mode.
- **Risks:**
  - High-impact runtime behavior: wrong context computation/relabel can block sessions under enforcing mode.
  - `select_context` vs `env_params` conflict is only logged then coerced (non-fatal), which may surprise operators.
  - Extensive conditional behavior on SELinux/audit compile-time/runtime state increases edge-case surface.
- **Study notes:** Keep mental model as reversible state machine: capture previous state -> compute new -> apply -> restore; failures are often permissive-mode dependent.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/pam_selinux_check.8`
- **Purpose:** Manpage for `pam_selinux_check` diagnostic login utility.
- **Important symbols/config:** Service name expectation `/etc/pam.d/pam_selinux_check`; exit code convention (0 success, nonzero failure).
- **Dependencies:** PAM service file and local PAM stack configuration.
- **Integration role:** Operational test harness documentation, not core module behavior.
- **Risks:** Doc claims prompting behavior with no args; implementation does not clearly match.
- **Study notes:** Consider this legacy diagnostic doc; validate behavior against source before relying on it.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/pam_selinux_check.c`
- **Purpose:** Small PAM client program to authenticate/open session and then exec `/bin/sh` to test `pam_selinux` effects.
- **Important symbols/config:**
  - `SERVICE_NAME` fixed to `pam_selinux_check`.
  - `authenticate_via_pam()` uses `misc_conv`, `pam_start`, `pam_authenticate`, `pam_open_session`.
  - Parent waits for child then closes PAM session; child `execv("/bin/sh", ...)`.
- **Dependencies:** PAM application API (`pam_appl`, `pam_misc`), libc process/signal/wait primitives.
- **Integration role:** Developer/operator helper for manual session/context testing.
- **Risks:**
  - Environment explicitly unsanitized before shell exec (comment notes `LD_PRELOAD` risk).
  - Uses `argv[1]` as user without validating `argc >= 2`; behavior diverges from manpage “prompt for user”.
  - Error handling uses `exit()` paths that may skip some cleanup in failures.
- **Study notes:** Treat as unsafe test binary for controlled environments only; not production login path.

### FILE: `sources/base-system/linux-pam/modules/pam_selinux/tst-pam_selinux`
- **Purpose:** Minimal shell test invoking shared test harness to `dlopen` `.libs/pam_selinux.so`.
- **Important symbols/config:** `../../tests/tst-dlopen .libs/pam_selinux.so`.
- **Dependencies:** Built module in `.libs`, shared `tst-dlopen` script/binary.
- **Integration role:** ABI/loadability smoke check in test suite.
- **Risks:** Only verifies load succeeds; does not exercise session semantics or SELinux behavior.
- **Study notes:** Useful for catching link/export errors (e.g., `module.map` issues), not logic regressions.

