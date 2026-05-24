# Research: sources/base-system/openssh-portable/auth2-hostbased.c

Source group: `group-004254-34f2ef4e1902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/PROTOCOL.mux`
- **Purpose:** Spec for SSH ControlMaster multiplexing protocol over Unix sockets.
- **Important symbols/config:** Message framing (`uint32 length`, `uint32 type`), protocol version `4`, request/reply IDs, passenger mode (`MUX_C_NEW_SESSION`, `MUX_C_NEW_STDIO_FWD`), proxy mode (`MUX_C_PROXY`), forward management (`MUX_C_OPEN_FWD`/`CLOSE_FWD`), status messages (`MUX_S_OK`, `MUX_S_FAILURE`, etc.).
- **Dependencies/integration:** Consumed by `ssh(1)` master/client control connection logic and fd-passing behavior.
- **Risks/study notes:** Mixed sync/async semantics (immediate replies vs long-lived sessions), fd-order correctness is critical, proxy mode changes framing entirely, TODO list signals unfinished management capabilities.

### `sources/base-system/openssh-portable/PROTOCOL.sshsig`
- **Purpose:** Defines detached armored SSH signature format (`SSHSIG`) compatible with SSH keys.
- **Important symbols/config:** Armor markers, `MAGIC_PREAMBLE`, `SIG_VERSION=1`, mandatory non-empty `namespace`, hash algorithms (`sha256`/`sha512`), RSA must use SHA-2 variants.
- **Dependencies/integration:** Used by signing/verifying tooling that serializes SSH wire-format keys/signatures.
- **Risks/study notes:** Namespace misuse enables cross-protocol confusion; reject unsupported versions; reserved fields are forward-compatibility hooks.

### `sources/base-system/openssh-portable/PROTOCOL.u2f`
- **Purpose:** OpenSSH design for FIDO/U2F security-key types, signatures, and agent integration.
- **Important symbols/config:** `sk-*` key/cert types, private key fields (`flags`, `key_handle`, `application`), attestation formats (`ssh-sk-attest-v01/v00`), webauthn algorithm name, agent extension `sk-provider@openssh.com`.
- **Dependencies/integration:** Connects ssh/sshd/ssh-agent to middleware (`sk-api.h`) and optionally libfido2/HID transports.
- **Risks/study notes:** Attestation privacy tradeoff, signature counter semantics, middleware API versioning (`SSH_SK_VERSION_MAJOR`) and option compatibility handling are security-sensitive.

### `sources/base-system/openssh-portable/README`
- **Purpose:** Legacy project overview for portable OpenSSH and contribution/reporting channels.
- **Important symbols/config:** Points to release notes, bug reporting, INSTALL.
- **Dependencies/integration:** Human-facing orientation; historical context for portability scope.
- **Risks/study notes:** Some process details are historical and may diverge from current README.md flow.

### `sources/base-system/openssh-portable/README.dns`
- **Purpose:** How to publish/consume SSHFP DNS records for host key verification.
- **Important symbols/config:** `ssh-keygen -r ... -g`, client `VerifyHostKeyDNS yes`.
- **Dependencies/integration:** DNS zone management + client hostkey verification path.
- **Risks/study notes:** Security depends on signed DNS integrity (DNSSEC context implied by RFC4255 usage).

### `sources/base-system/openssh-portable/README.md`
- **Purpose:** Primary modern project README: features, build, deps, docs, development channels.
- **Important symbols/config:** Optional deps (`libcrypto`, `zlib`, `libfido2`), common `./configure` flags (`--with-pam`, `--with-kerberos5`, etc.).
- **Dependencies/integration:** Build/distribution entrypoint for portable users.
- **Risks/study notes:** Build feature set is highly dependency/platform dependent; docs emphasize man pages as canonical.

### `sources/base-system/openssh-portable/README.platform`
- **Purpose:** Platform-specific behavior/quirks (AIX, Cygwin, Darwin, Linux, Solaris, PAM).
- **Important symbols/config:** AIX `BROKEN_GETADDRINFO`, Solaris BSM event ID guidance, PAM `/etc/nologin` behavior change.
- **Dependencies/integration:** Configure/build/runtime portability decisions.
- **Risks/study notes:** Many notes are version-sensitive and partially historical; validate against current target OS releases.

### `sources/base-system/openssh-portable/README.privsep`
- **Purpose:** Explains mandatory privilege separation model and setup.
- **Important symbols/config:** default chroot `/var/empty`, user/group `sshd`, configure overrides (`--with-privsep-*`).
- **Dependencies/integration:** sshd pre-auth/post-auth process model and account provisioning.
- **Risks/study notes:** Misconfigured privsep account/chroot breaks startup or weakens containment.

### `sources/base-system/openssh-portable/README.tun`
- **Purpose:** Operational guide for SSH tun(4)-based VPN tunneling.
- **Important symbols/config:** `PermitTunnel`, authorized_keys `tunnel=...`, client `Tunnel/TunnelDevice`.
- **Dependencies/integration:** sshd config + OS tunnel interface tooling.
- **Risks/study notes:** TCP-over-TCP overhead and operational fragility; document itself recommends IPSec for permanent robust VPNs.

### `sources/base-system/openssh-portable/SECURITY.md`
- **Purpose:** Minimal pointer to security reporting process.
- **Important symbols/config:** directs to OpenSSH security page.
- **Dependencies/integration:** Security disclosure workflow.
- **Risks/study notes:** Keep aligned with current official contact path.

### `sources/base-system/openssh-portable/TODO`
- **Purpose:** Historical backlog across docs, portability, auth, configure cleanup, packaging, privsep gaps.
- **Important symbols/config:** recurring PAM/PrivSep/platform items, build/link-order issues.
- **Dependencies/integration:** Indicates technical debt and long-tail portability concerns.
- **Risks/study notes:** Not authoritative for current roadmap; treat as context, not guaranteed active tasks.

### `sources/base-system/openssh-portable/addr.c`
- **Purpose:** Core IP address utility layer (`xaddr`) for parse/format/mask/match operations.
- **Important symbols/config:** `addr_pton[_cidr]`, `addr_ntop`, `addr_netmask`, `addr_netmatch`, `addr_increment`, AF_INET/AF_INET6 handling including scope IDs.
- **Dependencies/integration:** Used by access-control and CIDR matching paths.
- **Risks/study notes:** Strict CIDR parsing returns `-2` for inconsistent host bits; callers must distinguish parse vs semantic errors.

### `sources/base-system/openssh-portable/addr.h`
- **Purpose:** Public interface for address helpers and `struct xaddr`.
- **Important symbols/config:** union views (`addr8/16/32`, `v4`, `v6`), API declarations for masking/matching/convert.
- **Dependencies/integration:** Shared primitive type for networking/auth matching modules.
- **Risks/study notes:** API expects family consistency across operands; misuse yields `-1`.

### `sources/base-system/openssh-portable/addrmatch.c`
- **Purpose:** Address list matching against CIDR and wildcard policies.
- **Important symbols/config:** `addr_match_list` (supports `!` negation + wildcard fallback), `addr_match_cidr_list` (CIDR-only strict parser).
- **Dependencies/integration:** Consumed by auth option parsing and host/source restrictions.
- **Risks/study notes:** Pre-auth input hardening exists (length/charset checks) but callers must handle tri-state returns carefully.

### `sources/base-system/openssh-portable/atomicio.c`
- **Purpose:** “All-bytes” read/write wrappers over partial I/O + EINTR/EAGAIN handling.
- **Important symbols/config:** `atomicio6`, `atomiciov6` with optional callback progress hooks; poll retry loops.
- **Dependencies/integration:** Widely used in protocol I/O to avoid short read/write bugs.
- **Risks/study notes:** On hard errors returns `0`; callers must inspect errno/returned count semantics correctly.

### `sources/base-system/openssh-portable/atomicio.h`
- **Purpose:** Public prototypes/macros for atomic I/O helpers.
- **Important symbols/config:** `atomicio*`, `atomiciov*`, `vwrite` cast macro.
- **Dependencies/integration:** Included by transport and utility components doing fd I/O.
- **Risks/study notes:** Function pointer signatures must match exactly to avoid UB from casts.

### `sources/base-system/openssh-portable/audit-bsm.c`
- **Purpose:** Solaris/BSM audit backend for sshd auth/session events.
- **Important symbols/config:** `AUE_openssh` event id, `audit_event()` mapping, terminal ID capture, `selected()` preselection check.
- **Dependencies/integration:** Requires `USE_BSM_AUDIT`, libbsm APIs, and global `the_authctxt`.
- **Risks/study notes:** Significant platform `#ifdef` complexity (`BROKEN_BSM_API`, IPv4/IPv6 variants); some API overlap TODO remains unresolved.

### `sources/base-system/openssh-portable/audit-linux.c`
- **Purpose:** Linux audit backend using `libaudit`.
- **Important symbols/config:** `linux_audit_record_event()`, `AUDIT_USER_LOGIN`, failure-event mapping in `audit_event`.
- **Dependencies/integration:** Enabled via `USE_LINUX_AUDIT`; hooks into sshd audit interface.
- **Risks/study notes:** If audit subsystem unavailable, behavior differs (`allow` vs `block` cases); partial implementation (some hooks “not implemented”).

### `sources/base-system/openssh-portable/audit.c`
- **Purpose:** Common audit helpers + fallback no-op/debug implementation.
- **Important symbols/config:** `audit_classify_auth`, `audit_username`, `audit_event_lookup`; conditional null backend when no custom module.
- **Dependencies/integration:** Central dispatch point for audit events from auth flow.
- **Risks/study notes:** Uses global auth context that may be unset early/late in connection lifecycle.

### `sources/base-system/openssh-portable/audit.h`
- **Purpose:** Audit API and event enum contract.
- **Important symbols/config:** `ssh_audit_event_t` values, function prototypes for connection/session/command/auth events.
- **Dependencies/integration:** Implemented by platform audit backends and called by auth/session code.
- **Risks/study notes:** Event taxonomy must stay synchronized with backend mappings.

### `sources/base-system/openssh-portable/auth-bsdauth.c`
- **Purpose:** BSD Auth keyboard-interactive device implementation.
- **Important symbols/config:** `bsdauth_query/respond/free_ctx`, `mm_bsdauth_device`.
- **Dependencies/integration:** Enabled under `BSD_AUTH`; integrated through keyboard-interactive framework.
- **Risks/study notes:** Session reuse and challenge lifecycle (`authctxt->as`) must remain consistent to avoid stale auth state.

### `sources/base-system/openssh-portable/auth-krb5.c`
- **Purpose:** Kerberos V5 password auth and credential cache setup/cleanup.
- **Important symbols/config:** `auth_krb5_password`, `krb5_cleanup_proc`, `ssh_krb5_cc_gen`; Heimdal vs MIT codepaths.
- **Dependencies/integration:** `KRB5`, optional PAM env export (`KRB5CCNAME`), uid switching for cache file safety.
- **Risks/study notes:** Complex error/cleanup handling and uid transitions are high-risk; fallback semantics depend on `kerberos_or_local_passwd`.

### `sources/base-system/openssh-portable/auth-options.c`
- **Purpose:** Parse, merge, copy, and serialize key/cert auth options.
- **Important symbols/config:** `sshauthopt_parse`, `sshauthopt_from_cert`, `sshauthopt_merge`, permit directives, `restrict`, `force-command`, `source-address`, env/forward lists.
- **Dependencies/integration:** Consumed by authorized_keys/cert validation and monitor IPC serialization.
- **Risks/study notes:** Large untrusted-input surface; option precedence/merge logic is subtle and security-relevant.

### `sources/base-system/openssh-portable/auth-options.h`
- **Purpose:** Data model and limits for authentication options.
- **Important symbols/config:** `struct sshauthopt`, `SSH_AUTHOPT_PERMIT_MAX`, `SSH_AUTHOPT_ENV_MAX`.
- **Dependencies/integration:** Shared contract across auth parser, cert parser, and session restriction logic.
- **Risks/study notes:** Limits prevent resource abuse; callers must enforce both host-cert and host-key source constraints where required.

### `sources/base-system/openssh-portable/auth-pam.c`
- **Purpose:** Full PAM integration for auth, account checks, session, env propagation.
- **Important symbols/config:** keyboard-interactive PAM device, thread/process shim, `sshpam_init`, `do_pam_account`, `do_pam_session`, `sshpam_auth_passwd`.
- **Dependencies/integration:** `USE_PAM`, monitor/privsep flow, auth options restrictions (force password change disables forwarding).
- **Risks/study notes:** Most complex auth backend here; global mutable state and pseudo-thread emulation are fragile, cleanup ordering is critical.

### `sources/base-system/openssh-portable/auth-pam.h`
- **Purpose:** PAM integration interface declarations.
- **Important symbols/config:** start/finish/session/account/env APIs and helper state functions.
- **Dependencies/integration:** Included by core auth/session code when PAM enabled.
- **Risks/study notes:** Build-time gating (`USE_PAM`) can hide missing-call paths during testing on non-PAM platforms.

### `sources/base-system/openssh-portable/auth-passwd.c`
- **Purpose:** Password-auth orchestration and fallback to platform `sys_auth_passwd`.
- **Important symbols/config:** `auth_password`, max password length guard, root/empty-password checks, optional KRB5/PAM/Cygwin/BSD shadow branches.
- **Dependencies/integration:** Called by password method handler and `none` empty-password path.
- **Risks/study notes:** Security behavior depends heavily on compile-time backend selection and runtime options.

### `sources/base-system/openssh-portable/auth-rhosts.c`
- **Purpose:** Legacy `.rhosts/.shosts/hosts.equiv` host-based trust checks.
- **Important symbols/config:** `check_rhosts_file`, `auth_rhosts2`, strict mode ownership/mode checks, netgroup support.
- **Dependencies/integration:** Used by hostbased auth path.
- **Risks/study notes:** Legacy trust model is risky by design; strict file mode checks are essential safeguards.

### `sources/base-system/openssh-portable/auth-shadow.c`
- **Purpose:** Shadow password/account expiry checks and warning messaging.
- **Important symbols/config:** `auth_shadow_acctexpired`, `auth_shadow_pwexpired`, day-based calculations into `loginmsg`.
- **Dependencies/integration:** Enabled with `USE_SHADOW && HAS_SHADOW_EXPIRE`; called in password auth flows.
- **Risks/study notes:** Platform-specific semantics (`sp_*` fields, HP-UX trusted mode branch) can cause subtle policy divergence.

### `sources/base-system/openssh-portable/auth-sia.c`
- **Purpose:** OSF/Tru64 SIA authentication and session establishment.
- **Important symbols/config:** `sys_auth_passwd` (SIA), `session_setup_sia`.
- **Dependencies/integration:** `HAVE_OSF_SIA`, uses canonical hostname + SIA entity/session APIs.
- **Risks/study notes:** Niche platform path; low test frequency risk and privilege/session transitions deserve focused review.

### `sources/base-system/openssh-portable/auth-sia.h`
- **Purpose:** Header for SIA session setup API.
- **Important symbols/config:** `session_setup_sia` prototype.
- **Dependencies/integration:** Conditional inclusion for OSF SIA builds.
- **Risks/study notes:** Minimal surface; correctness mostly in implementation file.

### `sources/base-system/openssh-portable/auth.c`
- **Purpose:** Central server auth framework: user allowance checks, logging, option activation, helper utilities.
- **Important symbols/config:** `allowed_user`, `auth_log`, `auth_root_allowed`, `getpwnamallow`, `auth_activate_options`, `auth_restrict_session`, debug buffers.
- **Dependencies/integration:** Core glue across server options, audit, hostfile checks, group access, auth methods.
- **Risks/study notes:** High-impact policy code; ordering of checks and logging/audit side effects affects both security posture and observability.

### `sources/base-system/openssh-portable/auth.h`
- **Purpose:** Main auth subsystem contracts and `Authctxt` state definition.
- **Important symbols/config:** `Authctxt`, `Authmethod`, `KbdintDevice`, function prototypes for all auth backends and helpers.
- **Dependencies/integration:** Shared by virtually all auth/auth2 modules.
- **Risks/study notes:** Struct field lifecycle (global + per-connection) is complex; stale pointers/cleanup bugs here propagate widely.

### `sources/base-system/openssh-portable/auth2-chall.c`
- **Purpose:** SSH2 keyboard-interactive orchestration across pluggable devices (PAM/BSD auth).
- **Important symbols/config:** `KbdintAuthctxt`, device list selection, `auth2_challenge_start`, `input_userauth_info_response`.
- **Dependencies/integration:** Dispatch handlers for `SSH2_MSG_USERAUTH_INFO_*`, ties to auth method sequencing.
- **Risks/study notes:** Stateful multi-round protocol; device iteration and `postponed` handling are easy regression points.

### `sources/base-system/openssh-portable/auth2-gss.c`
- **Purpose:** SSH2 `gssapi-with-mic` server-side method flow.
- **Important symbols/config:** mechanism negotiation (`SSH_GSSAPI_MAX_MECHS`), token/MIC handlers, dispatch transitions.
- **Dependencies/integration:** `GSSAPI` + monitor wrappers for privileged operations.
- **Risks/study notes:** Multiple message states and error-token handling; incorrect dispatch cleanup can leave auth state inconsistent.

### `sources/base-system/openssh-portable/auth2-hostbased.c`
- **Purpose:** SSH2 hostbased auth handler and host key policy validation.
- **Important symbols/config:** `userauth_hostbased`, `hostbased_key_allowed`, accepted alg filters, cert checks, rhosts + known_hosts validation.
- **Dependencies/integration:** Uses auth-rhosts, key revocation checks, hostfile lookup, monitor verify.
- **Risks/study notes:** Sensitive to canonical hostname logic and config (`HostbasedUsesNameFromPacketOnly`); cert/host matching failures must remain strict.

### `sources/base-system/openssh-portable/auth2-kbdint.c`
- **Purpose:** Entry-point SSH2 method handler for keyboard-interactive.
- **Important symbols/config:** parses lang/devices and calls `auth2_challenge`.
- **Dependencies/integration:** Thin wrapper over `auth2-chall.c`.
- **Risks/study notes:** Minimal logic; correctness mostly depends on challenge subsystem behavior.

### `sources/base-system/openssh-portable/auth2-methods.c`
- **Purpose:** Defines auth-method configuration registry and validates `AuthenticationMethods` lists.
- **Important symbols/config:** `authmethod_cfgs[]`, `none_enabled`, `auth2_methods_valid`.
- **Dependencies/integration:** Used during config validation and runtime method-availability checks.
- **Risks/study notes:** Validation depends on enabled flags; synonym and submethod parsing correctness affects policy enforcement.

### `sources/base-system/openssh-portable/auth2-none.c`
- **Purpose:** SSH2 `none` method handler.
- **Important symbols/config:** disables further `none` attempts (`none_enabled=0`), optional empty-password auth shortcut.
- **Dependencies/integration:** First-step probing method in auth negotiation.
- **Risks/study notes:** Empty-password path must stay tightly gated by options.

### `sources/base-system/openssh-portable/auth2-passwd.c`
- **Purpose:** SSH2 password method packet parser/dispatcher to monitor password check.
- **Important symbols/config:** handles `change` flag (unsupported), secure wipe of password buffer (`freezero`).
- **Dependencies/integration:** Wraps `mm_auth_password` call in SSH packet handling.
- **Risks/study notes:** Password memory hygiene and parse robustness are key; password-change requests are intentionally rejected.

