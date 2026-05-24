# Research: sources/base-system/linux-pam/modules/pam_pwhistory/tst-pam_pwhistory-retval.c

Source group: `group-003743-9dbf7bef6618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_pwhistory/README.xml`
- **Purpose:** DocBook wrapper that assembles module docs into a readable README artifact.
- **Important symbols/config:** Uses `xi:include` pointers into `pam_pwhistory.8.xml` (`name`, `description`, `options`, `examples`, `author`).
- **Dependencies:** Requires XInclude-capable DocBook toolchain (`xmllint`/`xsltproc` in build).
- **Integration role:** Input to Meson `README.html` -> module `.txt` documentation generation.
- **Risks:** README content can silently drift if XML IDs in `pam_pwhistory.8.xml` are renamed.
- **Study notes:** This file is composition-only; substantive documentation lives in manpage XML.

### `sources/base-system/linux-pam/modules/pam_pwhistory/meson.build`
- **Purpose:** Shared per-module Meson recipe; for `pam_pwhistory`, defines build, docs, install targets, helper binary, and tests.
- **Important symbols/config:** `module`, `pam_module_src`, `pam_module_deps`, `PWHISTORY_HELPER` compile define (when SELinux dep found), `module.map`, manpage lists, `pwhistory_helper` executable, config install (`pwhistory.conf`).
- **Dependencies:** `libpam_internal_dep`, `libpam_dep`, plus for this module `libcrypt`, `libselinux`; tool deps: `xmllint`, `xsltproc`.
- **Integration role:** Produces `pam_pwhistory.so`, optional helper tooling/docs, and hooks tests (`dlopen`, retval test).
- **Risks:** SELinux-conditioned helper/doc behavior can differ across builds; easy to misread runtime behavior if build flags differ.
- **Study notes:** This file is generic for many PAM modules; only `if module == 'pam_pwhistory'` blocks are module-specific.

### `sources/base-system/linux-pam/modules/pam_pwhistory/module.map`
- **Purpose:** Linker version script controlling exported symbols.
- **Important symbols/config:** Exports only `pam_sm_chauthtok`; marks all other symbols local.
- **Dependencies:** GNU ld-style `--version-script`.
- **Integration role:** Enforces PAM plugin ABI surface.
- **Risks:** Missing export would make PAM stack calls fail at runtime.
- **Study notes:** Confirms module type is password-change only.

### `sources/base-system/linux-pam/modules/pam_pwhistory/opasswd.c`
- **Purpose:** Core history storage/check logic against `opasswd` file.
- **Important symbols/config:** `DEFAULT_OLD_PASSWORDS_FILE`, `opwd` struct, `parse_entry`, `compare_password`, `check_old_pass`, `save_old_pass`, `PAM_PWHISTORY_RUN_HELPER` flow on SELinux.
- **Dependencies:** `crypt`/`crypt_r`, passwd/shadow lookups (`pam_modutil_getpwnam/getspnam`), file I/O (`mkstemp`, `fchmod`, `fchown`, `fsync`, `rename`), PAM memory scrub helpers.
- **Integration role:** Called directly by module or by helper binary build mode (`HELPER_COMPILE`).
- **Risks:** No explicit file locking around `opasswd` update (concurrent writes can race); malformed matching user line may be dropped if parse fails; `rename`/backup creation error handling is limited.
- **Study notes:** History line format is `user:uid:count:hash[,hash...]`; code trims history to configured `howmany`.

### `sources/base-system/linux-pam/modules/pam_pwhistory/opasswd.h`
- **Purpose:** Shared interface/macros for module and helper builds.
- **Important symbols/config:** `PAM_PWHISTORY_RUN_HELPER`, `SELINUX_ENABLED`, `PAMH_ARG_DECL` (dual signature macro), prototypes for `check_old_pass`/`save_old_pass`.
- **Dependencies:** Optional SELinux headers; PAM types/format macros.
- **Integration role:** Unifies direct-module and helper-compiled code paths.
- **Risks:** Macro-based dual signatures increase maintenance fragility if prototypes drift.
- **Study notes:** Key abstraction point enabling privileged helper reuse of same logic.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pam_pwhistory.8.xml`
- **Purpose:** Primary module manpage.
- **Important symbols/config:** Options `debug`, `use_authtok`, `enforce_for_root`, `remember=N`, `retry=N`, `authtok_type=`, `file=`, `conf=`.
- **Dependencies:** References `pwhistory.conf(5)`, PAM docs.
- **Integration role:** User/admin-facing contract for behavior and stack usage.
- **Risks:** Explicitly warns weak fit with Kerberos/NIS/LDAP due to local-only history store.
- **Study notes:** CLI module options override config file values.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pam_pwhistory.c`
- **Purpose:** PAM entrypoint implementation for password-change history enforcement.
- **Important symbols/config:** `parse_option`, `pam_sm_chauthtok`, SELinux helper runners (`run_save_helper`, `run_check_helper`), retry loop and root enforcement logic.
- **Dependencies:** PAM APIs (`pam_get_user`, `pam_get_authtok`, `pam_set_item`, messaging), local helpers (`opasswd`, `pwhistory_config`), process primitives (`fork/execve/waitpid/pipe`) when SELinux path is used.
- **Integration role:** Called by PAM stack (`password` phase); persists old hash then validates new token against history.
- **Risks:** Helper IPC uses plaintext password over pipe (local process boundary); helper path compile-time defined; root enforcement depends on flags/options and can be surprising.
- **Study notes:** `remember==0` returns `PAM_IGNORE` (history effectively disabled).

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory.conf`
- **Purpose:** Example/default config template for module.
- **Important symbols/config:** `debug`, `enforce_for_root`, `remember`, `retry`, `file`.
- **Dependencies:** Parsed by `pam_modutil_search_key`.
- **Integration role:** System-level defaults consumed before per-module CLI overrides.
- **Risks:** Misconfigured relative `file` path is invalid and logged/error-prone.
- **Study notes:** Comments indicate intended defaults (`remember=10`, `retry=1`, file `/etc/security/opasswd`).

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory.conf.5.xml`
- **Purpose:** Manpage for config file semantics.
- **Important symbols/config:** Documents `name=value` parsing, comments with `#`, and same option set as module.
- **Dependencies:** DocBook/man tooling.
- **Integration role:** Admin guidance; complements module manpage.
- **Risks:** If docs and parser diverge, admins may apply unsupported values.
- **Study notes:** States config-file-based setup is preferred over long PAM command lines.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory_config.c`
- **Purpose:** Parser/loader for config-file defaults.
- **Important symbols/config:** `PWHISTORY_DEFAULT_CONF`, optional `VENDOR_PWHISTORY_DEFAULT_CONF` fallback, `parse_config_file`, key lookups via `pam_modutil_search_key`.
- **Dependencies:** PAM modutil key parser, `stat` for fallback decision, syslog for parse errors.
- **Integration role:** Runs before CLI option parsing so CLI can override loaded defaults.
- **Risks:** Numeric parsing uses `%u` into unsigned temp then assigns to signed ints; large values can overflow semantics later.
- **Study notes:** `conf=` in module args redirects parsing to alternate config file.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory_config.h`
- **Purpose:** Defines `options_t` and config parser interface.
- **Important symbols/config:** Fields: `debug`, `enforce_for_root`, `remember`, `tries`, `filename`.
- **Dependencies:** `pam_handle_t` via PAM ext header.
- **Integration role:** Shared contract between config parser and module logic.
- **Risks:** `filename` ownership can come from allocated config string or argv pointer; lifecycle assumptions matter.
- **Study notes:** Minimal state object for merged config + CLI policy.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory_helper.8.xml`
- **Purpose:** Manpage for internal SELinux helper executable.
- **Important symbols/config:** Describes helper as internal transport/check utility; not for direct app use.
- **Dependencies:** Built/installed conditionally with SELinux support.
- **Integration role:** Documents confinement-oriented architecture for privileged operations.
- **Risks:** If used directly, behavior is unsupported/internal.
- **Study notes:** Clarifies why helper exists: tighter MAC confinement when SELinux is enabled.

### `sources/base-system/linux-pam/modules/pam_pwhistory/pwhistory_helper.c`
- **Purpose:** Standalone helper process for `check`/`save` operations under SELinux path.
- **Important symbols/config:** `check_history`, `save_history`, `main` argument contract (`check` argc 5, `save` argc 6), stdin password pipe read.
- **Dependencies:** `pam_read_passwords`, `check_old_pass`/`save_old_pass` from shared code, syslog via `helper_log_err`.
- **Integration role:** Exec’d by module to perform sensitive file/hash operations in controlled context.
- **Risks:** Argument parsing uses `atoi` (weak validation); intentionally rejects tty invocation but still trusts caller-controlled args.
- **Study notes:** Clears password buffer with `pam_overwrite_array` after checking.

### `sources/base-system/linux-pam/modules/pam_pwhistory/tst-pam_pwhistory`
- **Purpose:** Legacy shell smoke test wrapper for `dlopen` of module `.so`.
- **Important symbols/config:** Calls `../../tests/tst-dlopen .libs/pam_pwhistory.so`.
- **Dependencies:** Test harness script and built shared object path.
- **Integration role:** Verifies module is loadable as plugin.
- **Risks:** Path-sensitive; tied to specific build layout (`.libs`).
- **Study notes:** Equivalent Meson test also exists (`test('dlopen ' + module, ...)`).

### `sources/base-system/linux-pam/modules/pam_pwhistory/tst-pam_pwhistory-retval.c`
- **Purpose:** C-level regression test for return values, especially `PAM_USER_UNKNOWN` on password change.
- **Important symbols/config:** Generates temporary PAM service file; uses `pam_start_confdir`, checks auth/account/session return `PAM_MODULE_UNKNOWN`, `pam_chauthtok` returns `PAM_USER_UNKNOWN`.
- **Dependencies:** PAM app API, local `test_assert.h`, runtime module path via `LTDIR`.
- **Integration role:** Confirms exported module behavior in stack contexts where only password hook exists.
- **Risks:** Assumes no conversation callbacks are needed for this path; environment/path must correctly locate built module.
- **Study notes:** Good template for understanding module-type scoping side effects in PAM stacks.

