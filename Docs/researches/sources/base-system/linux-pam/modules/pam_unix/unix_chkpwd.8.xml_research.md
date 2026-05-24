# Research: sources/base-system/linux-pam/modules/pam_unix/unix_chkpwd.8.xml

Source group: `group-003757-3de922a1ab90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/README.xml`
- **Purpose:** DocBook wrapper article for module README output.
- **Key symbols/config:** Uses `xi:include` + `xpointer(id(...))` to pull title/description/options/examples/author from `pam_unix.8.xml`.
- **Dependencies/integration:** Built via `meson.build` README target (`xsltproc` -> HTML -> text doc install).
- **Risks/study notes:** README content is fully coupled to manpage IDs; ID changes in `pam_unix.8.xml` will silently break sections.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/audit.c`
- **Purpose:** Shared audit logging helper for pam_unix helper binaries.
- **Key symbols/config:** `audit_log(int type, const char *uname, int retval)`, compiled only with `HAVE_LIBAUDIT`; tags message with `"PAM:" HELPER_COMPILE`.
- **Dependencies/integration:** Uses `libaudit` (`audit_open`, `audit_log_acct_message`, `audit_close`), `helper_log_err` from `passverify`.
- **Risks/study notes:** Returns success when kernel audit unsupported; treats `-EPERM` as non-fatal for non-root callers.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/audit.h`
- **Purpose:** Declaration for audit helper API.
- **Key symbols/config:** `audit_log(int type, const char *uname, int rc);`
- **Dependencies/integration:** Included by `unix_chkpwd.c` and `unix_update.c` under `HAVE_LIBAUDIT`.
- **Risks/study notes:** Minimal header; behavior entirely in `audit.c`.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/bigcrypt.c`
- **Purpose:** Implements DEC C2-style segmented `bigcrypt` hashing/verification compatibility.
- **Key symbols/config:** Segment constants (`SEGMENT_SIZE=8`, `MAX_PASS_LEN=16`), uses iterative `crypt`/`crypt_r` with salt chaining.
- **Dependencies/integration:** Used by `passverify.c` for legacy hash verify and password creation when `bigcrypt`/DES path chosen.
- **Risks/study notes:** Legacy weak scheme; truncation/segmentation behavior is compatibility-driven; returns heap buffer (caller must free).

### FILE: `sources/base-system/linux-pam/modules/pam_unix/bigcrypt.h`
- **Purpose:** Public prototype for `bigcrypt`.
- **Key symbols/config:** `char *bigcrypt(const char *key, const char *salt);`
- **Dependencies/integration:** Included by passwd/hash code and test utility.
- **Risks/study notes:** Ownership semantics (allocated return) are implicit, not documented in header.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/bigcrypt_main.c`
- **Purpose:** Small CLI test driver for `bigcrypt`.
- **Key symbols/config:** Expects `password salt` args; prints hash.
- **Dependencies/integration:** Built as `bigcrypt` executable in meson for local testing.
- **Risks/study notes:** No null-check before printing `bigcrypt()` return; potential crash on allocation failure.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/lckpwdf.-c`
- **Purpose:** Local fallback implementation of `lckpwdf/ulckpwdf` for passwd-file locking.
- **Key symbols/config:** `LOCKFILE "/etc/.pwd.lock"`, `TIMEOUT 15`, `fcntl(F_SETLKW)` + `alarm` timeout.
- **Dependencies/integration:** Included from `passverify.c` when `USE_LCKPWDF && !HAVE_LCKPWDF`.
- **Risks/study notes:** Marked as hack; directly unlinks lockfile on unlock; correctness depends on filesystem locking semantics and SELinux path.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/md5.c`
- **Purpose:** Core MD5 implementation (init/update/final/transform), parameterized by `MD5Name(...)`.
- **Key symbols/config:** `MD5STEP`, `F1..F4`, optional endian reversal via `HIGHFIRST`.
- **Dependencies/integration:** Included by `md5_good.c` and `md5_broken.c` to generate two algorithm variants.
- **Risks/study notes:** Cryptographically obsolete; retained for hash compatibility and opasswd history.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/md5.h`
- **Purpose:** MD5 API and context definitions for both “Good” and “Broken” variants.
- **Key symbols/config:** `MD5Context`, `GoodMD5*`, `BrokenMD5*`, `Goodcrypt_md5`, `Brokencrypt_md5`.
- **Dependencies/integration:** Shared by password hash verify/generation and history logic.
- **Risks/study notes:** Dual APIs exist for interoperability with historical/broken MD5 implementations.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/md5_broken.c`
- **Purpose:** Builds broken-endian MD5 and md5-crypt variant.
- **Key symbols/config:** `#define MD5Name(x) Broken##x`, includes `md5.c` + `md5_crypt.c`.
- **Dependencies/integration:** Used as fallback comparison path in `verify_pwd_hash` for `$1$` hashes.
- **Risks/study notes:** Inclusion-based codegen is concise but brittle for tooling/static analysis.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/md5_crypt.c`
- **Purpose:** Implements Unix MD5-crypt (`$1$`) password hashing.
- **Key symbols/config:** `itoa64`, `to64`, magic `$1$`, 1000-round mixing loop.
- **Dependencies/integration:** Instantiated twice (good/broken) by macro include model.
- **Risks/study notes:** Intentionally legacy; used for compatibility and old-password history, not modern security posture.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/md5_good.c`
- **Purpose:** Builds standard (“good”) endian MD5 + md5-crypt variant.
- **Key symbols/config:** `#define HIGHFIRST`, `#define MD5Name(x) Good##x`.
- **Dependencies/integration:** Primary MD5 path used first for `$1$` comparisons and wrapper generation.
- **Risks/study notes:** Shares same include-based maintenance risks as broken variant.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/meson.build`
- **Purpose:** Build/install/test/doc orchestration for PAM modules; this subdir includes pam_unix specifics.
- **Key symbols/config:** `module == 'pam_unix'` source list, helper macros `CHKPWD_HELPER`/`UPDATE_HELPER`, helper executables `unix_chkpwd`, `unix_update`, docs/man targets.
- **Dependencies/integration:** Links pam_unix with `libcrypt`, `libselinux`, `libtirpc`, `libnsl`; helpers add `libaudit`, `libpwaccess`.
- **Risks/study notes:** Feature gating is compile-time (`enable_pam_unix`, `libselinux.found()`, `enable_nis`); behavior divergence across distro build configs is significant.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/module.map`
- **Purpose:** Linker version script defining exported symbols for `pam_unix.so`.
- **Key symbols/config:** Exports PAM entry points only (`pam_sm_*`); everything else `local: *`.
- **Dependencies/integration:** Applied via `-Wl,--version-script` in meson.
- **Risks/study notes:** Prevents accidental ABI surface growth; missing export would break PAM loader integration.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/pam_unix.8.xml`
- **Purpose:** Authoritative user/admin documentation for pam_unix behavior and options.
- **Key symbols/config:** Documents auth/account/password/session roles; options include `nullok`, `nullresetok`, `yescrypt`, `rounds=`, `remember=`, `no_pass_expiry`, etc.
- **Dependencies/integration:** Source for manpage and README includes; reflects runtime flags parsed in `support.c`.
- **Risks/study notes:** Must stay aligned with actual parser/flags in `support.h` + `support.c`; some options are legacy/deprecated (`md5`, `remember`).

### FILE: `sources/base-system/linux-pam/modules/pam_unix/pam_unix_acct.c`
- **Purpose:** Account management entrypoint (`pam_sm_acct_mgmt`) and helper-based expiry check bridge.
- **Key symbols/config:** `_unix_run_verify_binary` invokes `unix_chkpwd user chkexpiry`; handles `UNIX_NO_PASS_EXPIRY`.
- **Dependencies/integration:** Uses `_set_ctrl`, `_unix_verify_user`, PAM data key `"unix_setcred_return"` from auth module.
- **Risks/study notes:** Signal handling around helper fork/exec is delicate; parsing helper stdout (`daysleft`) is a failure point.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/pam_unix_auth.c`
- **Purpose:** Auth and setcred PAM entrypoints.
- **Key symbols/config:** `AUTH_RETURN` macro stores auth result in PAM data `"unix_setcred_return"`; rejects usernames starting `+`/`-`.
- **Dependencies/integration:** Calls `_unix_blankpasswd`, `pam_get_authtok`, `_unix_verify_password`, `_set_ctrl`.
- **Risks/study notes:** Flow intentionally supports async conversation (`PAM_CONV_AGAIN` -> `PAM_INCOMPLETE`); blank-password policy hinges on control bits.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/pam_unix_passwd.c`
- **Purpose:** Password-change engine (`pam_sm_chauthtok`) including prelim/update phases, policy checks, and backend updates.
- **Key symbols/config:** `MAX_PASSWD_TRIES`, `check_old_password`, `_pam_unix_approve_pass`, `_do_setpass`, `_unix_verify_shadow`, optional NIS + SELinux helper path.
- **Dependencies/integration:** Heavy integration with `passverify.c` (hashing, locks, file updates), `support.c` controls, NIS RPC, `unix_update` helper.
- **Risks/study notes:** Complex control flow with multiple backends and lock transitions; race/error handling around lock/unlock + re-verify is security-critical.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/pam_unix_sess.c`
- **Purpose:** Session open/close PAM hooks with logging.
- **Key symbols/config:** `pam_sm_open_session`, `pam_sm_close_session`, obeys `quiet` option.
- **Dependencies/integration:** Pulls PAM_USER/PAM_SERVICE and login uid/name via `pam_modutil`.
- **Risks/study notes:** Mostly logging-only; failures are around missing PAM items.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/passverify.c`
- **Purpose:** Core credential verification, hash creation, shadow/account checks, lock handling, and `/etc/passwd`/`/etc/shadow`/`opasswd` update routines.
- **Key symbols/config:** `verify_pwd_hash`, `create_password_hash`, `get_account_info`, `check_shadow_expiry`, `save_old_password`, `unix_update_passwd`, `unix_update_shadow`, helper-mode functions behind `HELPER_COMPILE`.
- **Dependencies/integration:** Central shared backend for module and helper binaries; uses libcrypt, optional pwaccess, SELinux, optional local `lckpwdf` shim.
- **Risks/study notes:** High-risk file due to direct passwd/shadow rewrite logic, temp-file rename choreography, and algorithm branching; notable apparent bug in `su_sighandler` condition (`sig = SIGSERV`) warrants verification.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/passverify.h`
- **Purpose:** Public interface and macro adapters for normal module mode vs `HELPER_COMPILE` mode.
- **Key symbols/config:** `PAM_UNIX_RUN_HELPER`, `OLD_PASSWORDS_FILE`, `PAMH_ARG_DECL/PAMH_ARG` dual-signature macros.
- **Dependencies/integration:** Consumed across pam_unix core and helpers to keep shared backend callable in both contexts.
- **Risks/study notes:** Macro-based signature indirection is powerful but easy to misuse when adding new APIs.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/support.c`
- **Purpose:** Option parsing/control-bit construction, user-source lookup (`/etc/passwd`/NIS), auth failure tracking, helper invocation, and high-level verify wrappers.
- **Key symbols/config:** `_set_ctrl`, `unix_args` interpretation, `_unix_run_helper_binary`, `_unix_blankpasswd`, `_unix_verify_password`, `_unix_verify_user`.
- **Dependencies/integration:** Coordinates all PAM entrypoint files with `passverify` primitives and helper binaries.
- **Risks/study notes:** Control-bit logic is dense and security-sensitive; includes anti-user-enumeration timing equalization attempts in blank-password checks.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/support.h`
- **Purpose:** Control-flag model and internal function declarations for pam_unix.
- **Key symbols/config:** `UNIX_*` enum indices, `unix_args[]` token/mask/flag table, macros `on/off/set/unset`, `UNIX_DEFAULTS`.
- **Dependencies/integration:** Defines runtime semantics for options documented in manpage and parsed in `_set_ctrl`.
- **Risks/study notes:** Bitmask table is the behavioral contract; accidental mask/flag edits can silently alter security behavior.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/tst-pam_unix`
- **Purpose:** Minimal shell test ensuring module is dynamically loadable.
- **Key symbols/config:** Calls shared test harness `../../tests/tst-dlopen .libs/pam_unix.so`.
- **Dependencies/integration:** Complements meson `dlopen` test.
- **Risks/study notes:** Smoke-only; does not validate auth/account/password behavior.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/unix_chkpwd.8.xml`
- **Purpose:** Manpage for `unix_chkpwd` helper.
- **Key symbols/config:** Describes helper scope (verify current user password + shadow expiry), internal interface warning.
- **Dependencies/integration:** Installed only for pam_unix module builds.
- **Risks/study notes:** Documentation emphasizes non-public interface; callers should never depend on argv/stdin protocol.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/unix_chkpwd.c`
- **Purpose:** Privileged helper for password verification and shadow expiry checks.
- **Key symbols/config:** `_check_expiry`, `main` modes: `chkexpiry`, `nullok`, `nonull`; reads password from pipe; misuse deterrence via `isatty` check + sleep.
- **Dependencies/integration:** Uses `passverify` helper-mode APIs; invoked from `support.c` and `pam_unix_acct.c`; optional audit events.
- **Risks/study notes:** Security boundary component; user/uid cross-check and privilege-dropping logic are critical and should be regression-tested carefully.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/unix_update.8.xml`
- **Purpose:** Manpage for `unix_update` helper.
- **Key symbols/config:** Documents SELinux confinement use case and internal/non-public protocol.
- **Dependencies/integration:** Installed only when `libselinux` is available.
- **Risks/study notes:** Must track helper behavior in `unix_update.c`; user-facing CLI semantics are intentionally undocumented/stable only internally.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/unix_update.c`
- **Purpose:** Privileged helper to update passwd/shadow entries (primarily for SELinux-constrained callers).
- **Key symbols/config:** `set_password(forwho, shadow, remember)`, reads old/new passwords from stdin, enforces euid=0, uses `lock_pwdf`.
- **Dependencies/integration:** Called from `pam_unix_passwd.c` via `_unix_run_update_binary`; reuses `passverify` update/save routines; optional audit logging.
- **Risks/study notes:** Another security boundary; correctness of caller-uid verification + password recheck directly protects account takeover risk.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/yppasswd.h`
- **Purpose:** RPCGEN-generated NIS password-update protocol definitions.
- **Key symbols/config:** `xpasswd`, `yppasswd`, `YPPASSWDPROG`, `YPPASSWDVERS`, `YPPASSWDPROC_UPDATE`, XDR prototypes.
- **Dependencies/integration:** Used by NIS path in `pam_unix_passwd.c` and serializer in `yppasswd_xdr.c`.
- **Risks/study notes:** Generated interface should not be hand-edited; protocol compatibility matters for legacy NIS deployments.

### FILE: `sources/base-system/linux-pam/modules/pam_unix/yppasswd_xdr.c`
- **Purpose:** RPCGEN-generated XDR serializers for NIS password update structs.
- **Key symbols/config:** `xdr_passwd`, `xdr_yppasswd`.
- **Dependencies/integration:** Linked only when NIS support is enabled.
- **Risks/study notes:** Generated code, low maintenance; failure here blocks NIS password updates entirely.

