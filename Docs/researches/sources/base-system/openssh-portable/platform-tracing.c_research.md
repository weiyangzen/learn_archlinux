# Research: sources/base-system/openssh-portable/platform-tracing.c

Source group: `group-004263-7a96ed0086f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/packet.c`
- **Purpose:** Core SSH transport packet engine (SSH2 framing, encrypt/decrypt, MAC/AEAD handling, compression, rekey triggers, buffering, socket I/O, disconnect/error paths, and privsep state serialization).
- **Important symbols/configuration:** `session_state`, `packet_state`, `PACKET_MAX_SIZE`; rekey controls (`rekey_limit`, `rekey_interval`, block counters); queueing during KEX (`state->rekeying`, `TAILQ outgoing`); optional paths via `WITH_ZLIB`, `WITH_OPENSSL`, `PACKET_DEBUG`.
- **Dependencies:** `cipher.*`, `mac.*`, `kex.*`, `sshbuf.*`, `sshpkt_*` helpers, socket/poll/time APIs, zlib, OpenSSL.
- **Integration role:** Central glue between higher-level protocol handlers/dispatch and low-level fd reads/writes; almost every SSH message crosses this file.
- **Risks:** Subtle state-machine bugs (rekey + queued packets), seqnr wrap handling, MAC discard/timing paths, compression edge cases, mux mode differences, and serialization/deserialization mismatches in privsep.
- **Study notes:** Trace send path (`sshpkt_start` → `sshpkt_put*` → `sshpkt_send` → `ssh_packet_send2_wrapped`) and receive path (`ssh_packet_process_*` → `ssh_packet_read_poll2` → `ssh_packet_read_poll_seqnr`) before changing anything.

## `sources/base-system/openssh-portable/packet.h`
- **Purpose:** Public interface for packet/session transport layer and packet construction/parsing API.
- **Important symbols/configuration:** `struct ssh` (session, kex, dispatch table, cached peer/local addr/ports, key lists); `ssh_packet_*` lifecycle/rekey/I/O APIs; `sshpkt_*` typed put/get API.
- **Dependencies:** `dispatch.h`, OpenSSL type guards, `struct session_state` forward declaration.
- **Integration role:** Contract consumed broadly by client/server/session/channel/KEX code.
- **Risks:** API misuse (wrong packet lifecycle order, forgetting `sshpkt_get_end`, bad ownership assumptions for cached strings).
- **Study notes:** Treat `struct ssh` as shared global session context; many modules mutate fields directly.

## `sources/base-system/openssh-portable/pathnames.h`
- **Purpose:** Compile-time canonical filesystem paths for OpenSSH binaries, configs, keys, helper programs, sockets, and runtime files.
- **Important symbols/configuration:** `SSHDIR`, `_PATH_SERVER_CONFIG_FILE`, `_PATH_HOST_*_KEY_FILE`, user paths (`~/.ssh/*`), helper paths (`ssh-keysign`, `ssh-pkcs11-helper`, `ssh-sk-helper`), pid/chroot paths.
- **Dependencies:** Preprocessor overrides from build/system headers.
- **Integration role:** Shared constants used across client/server/tools.
- **Risks:** Packaging/port mismatches if distro paths differ and macros are not overridden.
- **Study notes:** Verify downstream build flags before editing defaults.

## `sources/base-system/openssh-portable/pkcs11.h`
- **Purpose:** Bundled PKCS#11 API header (Cryptoki v3.0) with compatibility and GNU-style naming support.
- **Important symbols/configuration:** `CRYPTOKI_COMPAT` vs `CRYPTOKI_GNU`; huge enum/macro surface (`CKM_*`, `CKA_*`, `CKR_*`); structs for mechanisms/params/function tables (`ck_function_list`, `ck_function_list_3_0`).
- **Dependencies:** Platform packing/declspec for Win32; C ABI compatibility requirements.
- **Integration role:** Type/function contract for PKCS#11 helper/provider integration.
- **Risks:** ABI breakage from edits, macro namespace collisions, token/vendor extension interpretation issues.
- **Study notes:** Prefer not modifying manually unless syncing to upstream PKCS#11/OpenSSH changes.

## `sources/base-system/openssh-portable/platform-listen.c`
- **Purpose:** Platform hooks around listen/fork/restart/session lifecycle.
- **Important symbols/configuration:** Conditional hooks: `LINUX_OOM_ADJUST`, `LINUX_MEMLOCK_ONFAULT`, `SYSTEMD_NOTIFY`, `USE_SOLARIS_PROCESS_CONTRACTS`.
- **Dependencies:** `openbsd-compat` platform helper shims.
- **Integration role:** Called by daemon control flow to apply OS-specific tuning and service-manager signaling.
- **Risks:** Build-time macro drift can silently disable intended hardening/tuning.
- **Study notes:** Check configure output/macros to understand which branches are active on target OS.

## `sources/base-system/openssh-portable/platform-misc.c`
- **Purpose:** Small platform utility: determines whether a UID is allowed to own system dirs.
- **Important symbols/configuration:** `platform_sys_dir_uid()`, optional `PLATFORM_SYS_DIR_UID`.
- **Dependencies:** compile-time macro only.
- **Integration role:** Ownership validation in filesystem/security checks.
- **Risks:** Incorrect macro value can broaden or over-restrict trusted owners.
- **Study notes:** Confirm distro policy for non-root trusted ownership before overrides.

## `sources/base-system/openssh-portable/platform-pledge.c`
- **Purpose:** Cross-platform approximation of OpenBSD `pledge` for selected binaries.
- **Important symbols/configuration:** `platform_pledge_agent`, `platform_pledge_sftp_server`, `platform_pledge_mux`; Solaris privilege-drop calls under `USE_SOLARIS_PRIVS`.
- **Dependencies:** Solaris privilege APIs via compat layer.
- **Integration role:** Post-startup privilege reduction hooks.
- **Risks:** On non-Solaris, these are no-ops; security expectations must account for that.
- **Study notes:** Threat model differs significantly by platform due to conditional implementation.

## `sources/base-system/openssh-portable/platform-tracing.c`
- **Purpose:** Disable process tracing/dumping with OS-specific mechanisms.
- **Important symbols/configuration:** FreeBSD `procctl(PROC_TRACE_CTL_DISABLE)`, Linux `prctl(PR_SET_DUMPABLE,0)`, Solaris `setpflags(__PROC_PROTECT)`, macOS `ptrace(PT_DENY_ATTACH)`; `strict` controls fatal-on-failure.
- **Dependencies:** kernel-specific headers/syscalls.
- **Integration role:** Hardening primitive used when secrets are resident.
- **Risks:** Partial support by kernel version; strict mode can terminate process on unsupported/failed calls.
- **Study notes:** Validate runtime behavior on older kernels (not just compile success).

## `sources/base-system/openssh-portable/platform.c`
- **Purpose:** Broad OS adaptation layer for uid privilege checks, user-context setup, PAM/SELinux/projects integration, account lock checks, and Kerberos naming hook.
- **Important symbols/configuration:** `platform_privileged_uidswap`, `platform_setusercontext*`, `platform_locked_account`; heavy macro gates (`WITH_SELINUX`, `USE_PAM`, `USE_SHADOW`, platform-specific blocks).
- **Dependencies:** `servconf` global `options`, PAM helpers, shadow/SELinux/Solaris/AIX/IRIX hooks.
- **Integration role:** Critical bridge between portable OpenSSH core and host account/security subsystems.
- **Risks:** Authentication/account-state regressions from platform macro combinations; subtle order dependencies (groups, PAM creds, chroot creds).
- **Study notes:** Review execution order with `session.c`/auth flow when debugging login issues.

## `sources/base-system/openssh-portable/platform.h`
- **Purpose:** Declarations for platform hook surface used by daemon/client components.
- **Important symbols/configuration:** Lifecycle hooks, user-context hooks, tracing disable, pledge-like calls, account lock and uid ownership checks.
- **Dependencies:** `pwd.h`, `sys/types.h`.
- **Integration role:** Stable interface boundary between portable core and per-platform implementations.
- **Risks:** Header/implementation drift if new hooks are added inconsistently.
- **Study notes:** Start here to map which platform behaviors are expected to exist.

## `sources/base-system/openssh-portable/poly1305.c`
- **Purpose:** Poly1305 one-shot authenticator implementation (Donna-style, unrolled arithmetic).
- **Important symbols/configuration:** `poly1305_auth`, clamp/multiply/reduce/finalize pipeline; 16-byte block processing, leftover handling.
- **Dependencies:** `poly1305.h`, fixed-width integer ops.
- **Integration role:** Cryptographic primitive likely used by AEAD constructions elsewhere.
- **Risks:** Constant-time properties are implementation-sensitive; any refactor can introduce side channels or correctness bugs.
- **Study notes:** Avoid stylistic rewrites; verify against known test vectors if touched.

## `sources/base-system/openssh-portable/poly1305.h`
- **Purpose:** Poly1305 constants and function prototype.
- **Important symbols/configuration:** `POLY1305_KEYLEN` (32), `POLY1305_TAGLEN` (16), bounded attributes on `poly1305_auth`.
- **Dependencies:** compiler attribute support variance.
- **Integration role:** Shared contract for callers and implementation.
- **Risks:** Attribute portability issues on non-GCC-like compilers.
- **Study notes:** Keep API minimal and stable for crypto call sites.

## `sources/base-system/openssh-portable/progressmeter.c`
- **Purpose:** Terminal progress display for transfers (percent, size, rate, ETA, stall detection).
- **Important symbols/configuration:** periodic `SIGALRM` updates, `SIGWINCH` resize handling, smoothing via `AGE_FACTOR`, `STALL_TIME`, width caps (`MAX_WINSIZE`), `can_output()` foreground process check.
- **Dependencies:** `atomicio`, `misc` formatting helpers (`asmprintf`, `xextendf`, `utf8` handling), tty/ioctl/signal/time APIs.
- **Integration role:** UX component used by file-transfer paths (e.g., scp/sftp frontend behavior).
- **Risks:** Signal-driven global state (not thread-safe), terminal control edge cases, formatting truncation correctness under multibyte names.
- **Study notes:** Changes should preserve async-signal safety assumptions and non-interactive silence behavior.

## `sources/base-system/openssh-portable/progressmeter.h`
- **Purpose:** Public API for progress meter lifecycle.
- **Important symbols/configuration:** `start_progress_meter`, `refresh_progress_meter`, `stop_progress_meter`.
- **Dependencies:** `off_t` type from including contexts.
- **Integration role:** Small interface used by transfer code to instrument byte counters.
- **Risks:** Caller must keep counter pointer valid for meter lifetime.
- **Study notes:** API is intentionally tiny; behavior mostly controlled by implementation globals.

