# Research: sources/security/libcap/contrib/sucap/sucap.pamconfig

Source group: `group-026757-3e1be8544204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/libcap/contrib/sucap/Makefile`
- **Purpose**: Builds a `su`-like test binary (`su`) for libcap `PURE1E` scenarios, linking against the in-tree `libcap.so` rather than system libcap.
- **Important symbols/config**:
  - `topdir`, `include ../../Make.Rules`: inherits global build flags/rules.
  - `LINKEXTRA=-Wl,-rpath,$(topdir)/libcap`: runtime linker path pinned to repo-built libcap.
  - `DEPS=../../libcap/libcap.so`: explicit dependency on in-tree shared library.
  - Compile defines `-DPAM_APP_NAME=\"sucap\"` to select PAM service name.
  - Post-build `setcap ...=p ./su` grants a fixed permitted capability set.
- **Dependencies**: toolchain (`CC` etc.), Linux PAM (`-lpam -lpam_misc`), libcap (`$(LIBCAPLIB)`), and sudo/setcap at build-time for capability assignment.
- **Integration role**: Makes the binary executable in capability mode without setuid root, enabling tests against `pam_cap.so`/PAM behavior.
- **Risks**:
  - Build step invokes `sudo setcap`; non-reproducible in CI unless privileged.
  - Hard-coded capability list may drift from runtime requirements.
  - `rpath` can mask system/lib mismatch issues.
- **Study notes**: Check `../../Make.Rules` and `LIBCAPLIB` resolution for exact linkage semantics across distros.

### `sources/security/libcap/contrib/sucap/README.md`
- **Purpose**: Documents provenance and intent: a libcap-adapted `su` for testing PAM + capabilities in `PURE1E` mode.
- **Important symbols/config**:
  - Calls out required `pam_unix.so` behavior tied to commit `bf9b1d8...` in linux-pam.
  - References upstream `SimplePAMApps-0.60` origin and derivative status.
  - Provides known issue context (`pam_cap.so` bugzilla link).
- **Dependencies**: Assumes compatible linux-pam behavior and PAM modules (`pam_unix`, `pam_cap`).
- **Integration role**: Serves as usage/assumption contract for this contrib test app.
- **Risks**:
  - Explicit warning that adaptation is “likely rife with bugs.”
  - External dependency on specific PAM commit means behavior may vary by system package version.
- **Study notes**: Validate local PAM version/module patch level before interpreting test failures as libcap defects.

### `sources/security/libcap/contrib/sucap/su.c`
- **Purpose**: Capability-based `su` replacement using PAM auth/account/session stacks, avoiding setuid-root model by managing Linux capabilities and UID transitions directly.
- **Important symbols/config**:
  - `PAM_APP_NAME` default `"su"` (overridden to `"sucap"` by Makefile define).
  - Capability/identity controls: `cap_set_proc`, `cap_setuid`, `CAP_CHOWN`, `CAP_SETGID`, `CAP_*`.
  - Safety/runtime constants: `TEMP_UID`, `SU_FAIL_DELAY`, `SLEEP_TO_KILL_CHILDREN`, defaults for shell/home.
  - PAM lifecycle: `do_pam_init` → `pam_authenticate` → `pam_acct_mgmt` → `pam_setcred` → `pam_open_session`/`pam_close_session`.
  - Session logging: utmp/wtmp helpers (`utmp_do_open_session`, `write_wtmp`, `utmp_do_close_session`).
  - Process launch path: `cap_new_launcher`/`cap_launch` with callback `launch_callback_fn`.
- **Dependencies**:
  - Headers/libs: PAM (`pam_appl`, `pam_misc`, `_pam_macros`), libcap (`sys/capability.h`), utmp/wtmp, termios, POSIX signals/process APIs.
  - Runtime PAM service config named by `PAM_APP_NAME`.
- **Integration role**:
  - Demonstrates/tests libcap + PAM interoperability in non-setuid flow.
  - Exercises environment handling, terminal ownership, credential setup, session accounting, and child shell execution.
- **Risks**:
  - Complex privilege choreography; failure paths can leave partial state (terminal owner, creds, session records) despite cleanup attempts.
  - Utmp/wtmp handling and DNS lookup (`gethostbyname`) are legacy and potentially brittle/blocking.
  - Hard failure on target UID `0` in `set_credentials` forbids switching to root (intentional but behaviorally distinct from classic `su`).
  - Potential code defect: in `utmp_open_session`, checks use `if (retval != PAM_SUCCESS)` after `pam_get_item` calls, but `retval` is a pointer parameter; likely intended `*retval`.
- **Study notes**:
  - Trace `all` vs `t_caps` semantics carefully; effective/permitted/inheritable transitions are central to behavior.
  - Verify `cap_launch` callback ordering and PAM handle ownership to ensure no double-end/invalid handle use in edge paths.

### `sources/security/libcap/contrib/sucap/sucap.pamconfig`
- **Purpose**: PAM service stack for `sucap` binary.
- **Important symbols/config**:
  - `auth required pam_cap.so config=/etc/security/capability.conf`
  - `auth/account/password/session required pam_unix.so`
- **Dependencies**: `pam_cap.so`, `pam_unix.so`, and `/etc/security/capability.conf`.
- **Integration role**: Defines authentication/session policy expected by `su.c` via `PAM_APP_NAME="sucap"`.
- **Risks**:
  - `required` on `pam_cap.so` means capability-config issues block auth.
  - Tight coupling to system PAM module behavior/version (as noted in README).
- **Study notes**: Confirm service file name mapping (typically `/etc/pam.d/sucap`) and ensure capability.conf entries align with the binary’s capability model.

