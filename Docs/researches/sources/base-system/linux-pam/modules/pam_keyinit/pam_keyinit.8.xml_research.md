# Research: sources/base-system/linux-pam/modules/pam_keyinit/pam_keyinit.8.xml

Source group: `group-003731-475e44923703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_keyinit/README.xml`
- **Purpose**: DocBook wrapper that assembles module README content from `pam_keyinit.8.xml` via XInclude.
- **Important structure**: Pulls only these IDs: `pam_keyinit-name`, `-description`, `-options`, `-examples`, `-author`.
- **Dependencies**: Requires XInclude-capable XML tooling (`xmllint`/`xsltproc` in build flow).
- **Integration role**: Source for generated module text docs (`README.html` -> `pam_keyinit.txt`) in Meson.
- **Risks**: Partial inclusion means sections like module types, return values, and see-also are omitted from README output.
- **Study notes**: This file is composition glue, not authoritative content; semantics live in `pam_keyinit.8.xml`.

### `sources/base-system/linux-pam/modules/pam_keyinit/meson.build`
- **Purpose**: Generic per-module Meson recipe used in each module directory; here it builds `pam_keyinit` shared PAM module + docs/tests.
- **Important symbols/config**:
  - `module = fs.name(meson.current_source_dir())` drives conditional logic.
  - `if module == 'pam_keyinit'` + `enable_pam_keyinit` gate can skip entire subdir (`subdir_done()`).
  - `shared_module(...)` builds `.so` with version script `module.map`.
  - Doc pipeline: validate XML (`xmllint`), generate manpages (`xsltproc`), generate README text via HTML conversion.
  - Test hook: `test('dlopen ' + module, tst_dlopen, args: [pam_module])`.
- **Dependencies**: For `pam_keyinit`, default deps are `libpam_internal_dep` and `libpam_dep` (no extra module-specific libs declared here).
- **Integration role**: Centralizes build/install/test conventions across PAM modules; ensures symbol exports, docs, and loader sanity checks are uniform.
- **Risks**: Shared template complexity can hide module-specific assumptions; conditional exits can make feature presence distro-config dependent.
- **Study notes**: For behavior questions, pair this with top-level Meson options (`enable_pam_keyinit`) and the module C source.

### `sources/base-system/linux-pam/modules/pam_keyinit/module.map`
- **Purpose**: Linker version script controlling exported symbols from `pam_keyinit.so`.
- **Important symbols**: Exports only `pam_sm_authenticate`, `pam_sm_close_session`, `pam_sm_open_session`, `pam_sm_setcred`; everything else is local.
- **Dependencies**: Consumed via `-Wl,--version-script=...` from Meson.
- **Integration role**: Enforces PAM ABI surface and prevents accidental symbol leakage.
- **Risks**: Export list must stay aligned with implemented entry points and documented module types.
- **Study notes**: Useful when debugging loader/link issues or unexpected symbol visibility.

### `sources/base-system/linux-pam/modules/pam_keyinit/pam_keyinit.8.xml`
- **Purpose**: Authoritative manpage for module behavior and configuration.
- **Important symbols/config**:
  - Options: `debug`, `force`, `revoke`.
  - Describes keyring operations: replace user-session keyring with new session keyring and link user keyring.
  - Recommends early placement in PAM stack for login sessions.
- **Dependencies**: References Linux keyring concepts (`user-session-keyring(7)`, `session-keyring(7)`, `user-keyring(7)`), PAM stack docs, and `keyctl`.
- **Integration role**: Operational guidance for PAM config authors (`session required pam_keyinit.so` example).
- **Risks**:
  - States “Only the session module type is provided,” but code/module map also expose auth/setcred hooks (auth returns ignore; setcred active). Potential doc/implementation mismatch for operators.
  - External URL for keyutils is historical.
- **Study notes**: Treat this as policy/usage source; validate claims against `pam_keyinit.c` for exact return behavior.

### `sources/base-system/linux-pam/modules/pam_keyinit/pam_keyinit.c`
- **Purpose**: Implements PAM module that ensures per-session kernel keyring setup and optional revocation.
- **Important symbols/config**:
  - Key constants: `KEY_SPEC_*`, `KEYCTL_*`.
  - State: `_Thread_local my_session_keyring`, `_Thread_local do_revoke`, `_Thread_local revoke_as_uid/gid`, `_Atomic session_counter`.
  - Core routines:
    - `do_keyinit(...)`: parse args, resolve user, temporary UID/GID switch, call `init_keyrings`.
    - `init_keyrings(...)`: compare current vs user-session keyring (unless `force`), join new session keyring, link user keyring.
    - `kill_keyrings(...)`: temporary identity switch + `KEYCTL_REVOKE`.
  - PAM hooks:
    - `pam_sm_authenticate` -> `PAM_IGNORE` (dummy).
    - `pam_sm_setcred` handles establish/delete cred paths.
    - `pam_sm_open_session` increments counter + initializes.
    - `pam_sm_close_session` decrements counter + optional revoke.
- **Dependencies**: Linux-specific syscalls (`__NR_keyctl`, set*uid/set*gid syscalls), PAM APIs (`pam_get_user`, `pam_modutil_getpwnam`, logging helpers), libc/system headers.
- **Integration role**: Runs in auth/session stages to set keyring context early so other PAM modules can attach tokens/keys.
- **Risks**:
  - Mixed global/thread-local lifecycle (`session_counter` global vs keyring/revoke state thread-local) can misbehave if PAM hooks run on different threads.
  - Uses raw syscall identity changes; failures in privilege transitions can leave partial state and return module errors.
  - Unknown module args are silently ignored.
  - On systems without keyring syscall support (`ENOSYS`), module silently succeeds (intentional but easy to miss operationally).
- **Study notes**: Verify thread model of host PAM consumer (login manager/daemon) when diagnosing revoke timing or leaked session keyrings.

### `sources/base-system/linux-pam/modules/pam_keyinit/tst-pam_keyinit`
- **Purpose**: Minimal shell test wrapper that attempts to `dlopen` `.libs/pam_keyinit.so`.
- **Important symbols/config**: Calls `../../tests/tst-dlopen .libs/pam_keyinit.so`.
- **Dependencies**: Relies on local test helper script/binary and libtool-style `.libs` layout.
- **Integration role**: Legacy/simple loadability smoke test; conceptually overlaps with Meson `test('dlopen ...')`.
- **Risks**: Path/layout assumptions may be build-system specific; can drift from Meson-native test paths.
- **Study notes**: Use as historical compatibility artifact unless the current CI explicitly invokes it.

