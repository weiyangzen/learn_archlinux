# Research: sources/base-system/sudo/plugins/sudoers/auth/secureware.c

Source group: `group-008330-4df4e7d55e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/auth/API`
- **Purpose:** Design note for the pluggable sudo authentication interface (`sudo_auth`), defining lifecycle hooks (`init/setup/verify/approval/cleanup/session`) and return semantics.
- **Important symbols/configuration:** `FLAG_DISABLED`, `FLAG_STANDALONE`, `FLAG_ONEANDONLY`, `FLAG_NONINTERACTIVE`; return codes `AUTH_SUCCESS`, `AUTH_FAILURE`, `AUTH_ERROR`, `AUTH_INTR`, `AUTH_NONINTERACTIVE`.
- **Dependencies:** Conceptual contract consumed by `sudo_auth.c` and implemented by per-method files.
- **Integration role:** Authoritative behavior spec for how methods are selected, prompted, and chained; especially standalone-vs-shared auth behavior.
- **Risks:** Marked “subject to change”; comments include historical signatures/field details that differ from newer code (e.g., context parameter additions), so code is the real source of truth.
- **Study notes:** Read together with `sudo_auth.h` and `sudo_auth.c`; use this as intent-level guidance, not strict ABI documentation.

## `sources/base-system/sudo/plugins/sudoers/auth/afs.c`
- **Purpose:** AFS password verification backend (`sudo_afs_verify`).
- **Important symbols/configuration:** Built only with `HAVE_AFS`; returns `AUTH_NONINTERACTIVE` if `-n`; uses `display_lecture(callback)`.
- **Dependencies:** AFS libs (`ka_StringToKey`, `ka_GetAdminToken`, `ka_UserAuthenticateGeneral`, `setpag`), sudo auth API, timestamp/lecture path.
- **Integration role:** Non-standalone verifier in auth chain; consumes password supplied by common flow.
- **Risks:** Legacy fallback path (`ka_UserAuthenticateGeneral`) is marked with “needed?” comment; `setpag()` side effects; AFS-specific behavior likely hard to test on modern systems.
- **Study notes:** Good example of credential-zeroing (`explicit_bzero` for key/token) after auth attempts.

## `sources/base-system/sudo/plugins/sudoers/auth/aix_auth.c`
- **Purpose:** AIX-native auth implementation with optional PAM handoff and password-expiry handling.
- **Important symbols/configuration:** `HAVE_AIXAUTH`; optional `HAVE_PAM`; `sudo_aix_authtype()` parses `/etc/security/login.cfg` (`usw` stanza, `auth_type`).
- **Dependencies:** AIX usersec APIs (`loginrestrictionsx`, `authenticatex`, `passwdexpiredx`), process/signal control for invoking `passwd`, sudo PAM helper.
- **Integration role:** Standalone method (`aixauth`) that can intentionally fail init to let PAM take over when AIX config says `PAM_AUTH`.
- **Risks:** Static file parsing of login.cfg is brittle; forking/executing `passwd` introduces runtime/env dependency; state/message memory handling must stay correct to avoid leaks/misreports.
- **Study notes:** The `sudo_aix_valid_message()` filter avoids showing standard “bad password” noise; cleanup unsets `AUTHSTATE` to avoid runas-user contamination.

## `sources/base-system/sudo/plugins/sudoers/auth/bsdauth.c`
- **Purpose:** OpenBSD/bsd_auth standalone authentication including approval checks.
- **Important symbols/configuration:** `HAVE_BSD_AUTH_H`; `struct bsdauth_state`; optional login style via `bsdauth_set_style`.
- **Dependencies:** `login_cap`/`bsd_auth` APIs (`login_getclass`, `auth_open`, `auth_setitem`, `auth_challenge`, `auth_userresponse`, `auth_approval`).
- **Integration role:** Standalone method that can do challenge/response and post-auth approval.
- **Risks:** Uses static state (`state`, `login_style`) shared across calls; signal handler swap around verify; challenge text parsing/reprompt logic can be edge-case sensitive.
- **Study notes:** Good reference for challenge-based prompt UX (`echo off` then optional `echo on` retry).

## `sources/base-system/sudo/plugins/sudoers/auth/dce.c`
- **Purpose:** DCE auth verifier (`sudo_dce_verify`) using OSF DCE login APIs.
- **Important symbols/configuration:** `HAVE_DCE`; helper `check_dce_status()` converts DCE status to user-visible errors.
- **Dependencies:** DCE libs (`sec_login_*`, `dce_error_inq_text`), sudo lecture/prompt flow.
- **Integration role:** Non-standalone verifier in method chain; validates identity, certifies server, sets/purges context.
- **Risks:** Legacy ecosystem dependency; many early returns increase importance of cleanup correctness; security-sensitive reliance on TGT/server certification path.
- **Study notes:** Contains explicit anti-spoofing step (`sec_login_certify_identity`) and explicit purge of credential context.

## `sources/base-system/sudo/plugins/sudoers/auth/kerb5.c`
- **Purpose:** Kerberos v5 auth method with setup/init/verify/cleanup and optional TGT verification path.
- **Important symbols/configuration:** `HAVE_KERB5`; optional `HAVE_KRB5_VERIFY_USER`; Heimdal/MIT compatibility macros; optional `SUDO_KRB5_INSTANCE`.
- **Dependencies:** Kerberos APIs (`krb5_*`), in-memory ccache (`MEMORY:sudocc_<pid>`), sudo prompt/log APIs.
- **Integration role:** Non-standalone method; customizes prompt to principal and verifies credentials before accepting auth.
- **Risks:** Static global state (`sudo_krb5_data`) is not reentrant/thread-safe; many compile-time API variants increase portability complexity; fallback verification path must be maintained carefully.
- **Study notes:** Security-relevant detail: when no `krb5_verify_user`, code explicitly verifies retrieved TGT against local host principal.

## `sources/base-system/sudo/plugins/sudoers/auth/pam.c`
- **Purpose:** PAM standalone auth implementation, including conversation handler, account approval, session open/close, and env merge.
- **Important symbols/configuration:** `HAVE_PAM`; service selection via `def_pam_service`, `def_pam_login_service`, `def_pam_askpass_service`; knobs like `def_pam_session`, `def_pam_setcred`, `def_passprompt_override`.
- **Dependencies:** PAM APIs (`pam_start/authenticate/acct_mgmt/chauthtok/open_session/...`), sudo conversation/log/env framework, optional gettext and HP-UX catalog filtering.
- **Integration role:** Primary standalone path on many systems; owns full auth lifecycle and optional session credential/environment management.
- **Risks:** Heavy static global state (`pamh`, prompt flags, filters, closure) limits reentrancy; nuanced prompt-selection logic may affect UX/security expectations; env merge can leak duplicate strings (noted in comment).
- **Study notes:** `converse()` is central: enforces noninteractive failure, handles PAM message styles, filters noisy info messages, and securely frees responses.

## `sources/base-system/sudo/plugins/sudoers/auth/passwd.c`
- **Purpose:** Traditional local password verification backend (`crypt` or plaintext fallback for very old platforms).
- **Important symbols/configuration:** `DESLEN`, `HAS_AGEINFO`; `HAVE_CRYPT` branch vs constant-time fallback matcher.
- **Dependencies:** shadow-password retrieval helpers (`sudo_setspent`, `sudo_getepw`, `sudo_endspent`), `crypt`/platform password DB behavior.
- **Integration role:** Default non-standalone auth method when enabled (`WITHOUT_PASSWD` not set).
- **Risks:** Legacy DES/aging handling complexity; behavior depends on platform crypt semantics; fallback plaintext compare path exists for systems lacking `crypt`.
- **Study notes:** Strong memory hygiene for secret data in cleanup (`freezero` of encrypted password copy).

## `sources/base-system/sudo/plugins/sudoers/auth/rfc1938.c`
- **Purpose:** One-time-password auth via S/Key or OPIE (RFC1938-style challenge/response).
- **Important symbols/configuration:** `HAVE_SKEY` / `HAVE_OPIE`; wrapper macros `rfc1938challenge` / `rfc1938verify`; `def_long_otp_prompt`.
- **Dependencies:** S/Key or OPIE libs, sudo prompt customization pipeline.
- **Integration role:** Non-standalone setup+verify method that injects OTP challenge into prompt.
- **Risks:** Uses static prompt/state buffers shared across invocations; behavior differs when method is `ONEANDONLY` (fatal if user missing from OTP DB) vs fallback-capable.
- **Study notes:** Prompt shaping logic trims trailing `:` from original prompt before appending challenge.

## `sources/base-system/sudo/plugins/sudoers/auth/secureware.c`
- **Purpose:** SecureWare/HP-UX/Tru64 style protected-password verification.
- **Important symbols/configuration:** `HAVE_GETPRPWNAM`; architecture-dependent crypt paths (`dispcrypt`, `bigcrypt`, `crypt_type` on alpha).
- **Dependencies:** platform security headers/APIs (`prot.h`, `hpsecurity.h` or `sys/security.h`), shadow retrieval helpers.
- **Integration role:** Optional non-standalone backend alternative to standard `passwd`.
- **Risks:** Highly platform-specific legacy code paths; conditional crypt variants can be fragile to modern toolchains.
- **Study notes:** Mirrors passwd backend pattern: init pulls encrypted secret, verify compares, cleanup wipes memory.

## `sources/base-system/sudo/plugins/sudoers/auth/securid5.c`
- **Purpose:** RSA SecurID v5 standalone authentication with ACE server transactions.
- **Important symbols/configuration:** `HAVE_SECURID`; `SDI_HANDLE` lifecycle via `AceInitialize`, `SD_Init`, `SD_Lock`, `SD_Check`, `SD_Next`, `SD_Close`.
- **Dependencies:** ACE/SecurID SDK headers/libs (`acexport.h`, `sdacmvls.h`), sudo prompt/console messaging.
- **Integration role:** Standalone method that performs its own prompting (`Enter your PASSCODE`) and multi-step token flows.
- **Risks:** Noninteractive behavior partly handled in init but verify still prompts directly; legacy SDK dependency; long multi-line challenge prompt is hard-coded.
- **Study notes:** Handles `ACM_NEXT_CODE_REQUIRED` and `ACM_NEW_PIN_REQUIRED`, but PIN setup is intentionally out of scope (returns error).

## `sources/base-system/sudo/plugins/sudoers/auth/sia.c`
- **Purpose:** SIA-based standalone auth and session establishment (historically Tru64/DEC).
- **Important symbols/configuration:** `HAVE_SIA_SES_INIT`; static globals `sudo_argc/sudo_argv/sudo_tty` retained across auth/session phases.
- **Dependencies:** SIA APIs (`sia_ses_init`, `sia_ses_authent`, `sia_ses_estab`, `sia_ses_launch`, `sia_ses_release`), sudo runas argv context.
- **Integration role:** Standalone auth backend with begin-session hook for target user context.
- **Risks:** Global mutable state and multi-step lifecycle are error-prone; session init/build depends on reconstructed argv fidelity.
- **Study notes:** Distinguishes fatal auth-stop (`SIASTOP` -> `AUTH_ERROR`) from ordinary auth failure.

## `sources/base-system/sudo/plugins/sudoers/auth/sudo_auth.c`
- **Purpose:** Central auth orchestrator: method registry, init/setup/verify loop, approval, cleanup, session hooks, and password prompting.
- **Important symbols/configuration:** `auth_switch[]` built with compile-time feature macros; standalone entries must come first; `standalone` global; retry count via `def_passwd_tries`.
- **Dependencies:** all auth backends via function pointers, sudo logging/auditing, timestamp lock callbacks, signal handling, conversation API.
- **Integration role:** Core control plane connecting policy/config to actual authentication behavior.
- **Risks:** Complex control flow around mixed standalone/non-standalone methods; signal-mask and suspend/resume correctness are security-critical; static global registry/state limits reentrancy.
- **Study notes:** `verify_user()` sequence is key: setup methods, optionally collect password once, iterate verifiers until non-`AUTH_FAILURE`, then normalize final logging/error semantics.

## `sources/base-system/sudo/plugins/sudoers/auth/sudo_auth.h`
- **Purpose:** Auth subsystem interface: `sudo_auth` struct, flags/macros, return code constants, and backend function prototypes.
- **Important symbols/configuration:** `AUTH_INTR` and `AUTH_NONINTERACTIVE` are fixed nontrivial constants (“rowhammer resistant” comment); `AUTH_ENTRY` macro initializes dispatch table entries.
- **Dependencies:** consumed by `sudo_auth.c` and each backend implementation.
- **Integration role:** Compile-time contract for plugin-style auth methods and dispatcher wiring.
- **Risks:** Interface drift risk versus older `API` note; many platform-conditional prototypes increase maintenance burden.
- **Study notes:** Read alongside `auth_switch[]` usage to understand which hooks are mandatory vs optional (`NULL` allowed).

