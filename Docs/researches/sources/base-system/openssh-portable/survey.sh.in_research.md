# Research: sources/base-system/openssh-portable/survey.sh.in

Source group: `group-004273-1168bff99636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/sshkey.h`
- **Purpose:** Central key abstraction/API for OpenSSH key types, certs, signing/verification, serialization, and fingerprinting.
- **Important symbols/config:** `enum sshkey_types` (RSA/ECDSA/ED25519 + cert + security-key variants), `struct sshkey`, `struct sshkey_cert`, `struct sshkey_impl{,_funcs}` plugin-style per-key backend, private format enums (`OPENSSH/PEM/PKCS8`), `SSH_RSA_MINIMUM_MODULUS_SIZE`, `SSH_KEY_MAX_SIGN_DATA_SIZE`.
- **Build-time behavior:** `WITH_OPENSSL` and `OPENSSL_HAS_ECC` gate crypto types; without OpenSSL, many crypto structs are `void` placeholders and some APIs become effectively unavailable.
- **Dependencies/integration:** Used broadly by auth, agent, key parsing, cert validation, and signature subsystems; depends on `sshbuf`, digest IDs, OpenSSL/libsodium-backed primitives in implementation files.
- **Risks:** Very large API surface and mixed public/internal declarations (`SSHKEY_INTERNAL`) increase coupling; misuse of shield/unshield or cert APIs can create subtle auth bugs.
- **Study notes:** Track flows: blob/file parse -> `sshkey` object -> policy checks -> sign/verify; map which functions are “wire format”, “disk format”, and “policy”.

## `sources/base-system/openssh-portable/sshlogin.c`
- **Purpose:** Login accounting glue (lastlog/utmp/wtmp-style recording) used by server session setup/teardown.
- **Important symbols/config:** `get_last_login_time`, `record_login`, `record_logout`, optional `record_utmp_only`; compile gates `NO_SSH_LASTLOG`, `CUSTOM_SYS_AUTH_GET_LASTLOGIN_MSG`, `LOGIN_NEEDS_UTMPX`.
- **Dependencies:** `loginrec.*` backend, global `loginmsg` buffer, `ServerOptions options.print_lastlog`, `sshbuf` formatting.
- **Integration role:** Called before/after session establishment to emit “Last login” message and write login records.
- **Risks:** Hostname/time strings are externally sourced; formatting path must stay robust. Ordering matters (lastlog read before write).
- **Study notes:** Follow `record_login` call chain from sshd session code and platform-specific `loginrec` implementation.

## `sources/base-system/openssh-portable/sshlogin.h`
- **Purpose:** Public prototypes for login-accounting functions.
- **Important symbols/config:** Declares `record_login/logout`, `get_last_login_time`, optional `record_utmp_only`.
- **Dependencies/integration:** Consumed by server-side session/login modules.
- **Risks:** Minimal; interface stability is key because many platform files depend on this header.
- **Study notes:** Pair with `loginrec.h` to understand actual storage backends.

## `sources/base-system/openssh-portable/sshpty.c`
- **Purpose:** PTY allocation, ownership/permissions, controlling-tty setup, window-size updates.
- **Important symbols/config:** `pty_allocate`, `pty_release`, `pty_make_controlling_tty`, `pty_setowner`, `pty_change_window_size`; platform guards (`__APPLE_PRIVPTY__`, `HAVE_OPENPTY`, `WITH_SELINUX`).
- **Dependencies:** libc PTY APIs (`openpty`, `ttyname`, `ioctl`, `setsid`), passwd/group DB, SELinux hook.
- **Integration role:** Core for interactive SSH sessions requiring terminal semantics.
- **Risks:** Permission/ownership failures are security-sensitive; controlling-tty logic is OS-fragile; truncation warning on tty name copy is intentional.
- **Study notes:** Verify per-OS behavior around `TIOCSCTTY`, `TIOCNOTTY`, and read-only FS fallback paths.

## `sources/base-system/openssh-portable/sshpty.h`
- **Purpose:** PTY/raw-mode API declarations shared by client/server tty code.
- **Important symbols/config:** PTY lifecycle functions + raw mode helpers (`enter_raw_mode`, `leave_raw_mode`, `get_saved_tio`).
- **Dependencies/integration:** Used by `sshtty.c` and session handling modules.
- **Risks:** Header exposes passwd-dependent API; callers must include proper system headers.
- **Study notes:** Distinguish local stdin raw mode helpers from remote PTY allocation functions.

## `sources/base-system/openssh-portable/sshsig.c`
- **Purpose:** Detached SSH signature implementation (armor/dearmor, sign/verify over buffers and FDs, allowed signers policy parsing).
- **Important symbols/config:** Signature envelope (`MAGIC_PREAMBLE`, `SIG_VERSION`), hash policy (`HASHALG_ALLOWED`, default `sha512`), RSA algorithm restrictions (`RSA_SIGN_ALLOWED`), options parser `sshsigopt_parse`.
- **Dependencies:** `sshbuf`, `sshkey`, digest API, pattern matching, option/time parsers; optional external signer callback for agent-backed signing.
- **Integration role:** Backend for `ssh-keygen -Y sign/verify` style workflows and allowed signers authorization.
- **Risks:** Namespace/hash mismatch handling is critical for domain separation; parsing `allowed_keys` lines must reject malformed options safely; FD hashing must preserve errno semantics (handled explicitly).
- **Study notes:** Trace verification pipeline: dearmor (optional) -> peek hash -> hash message/file -> parse envelope -> key/sig checks -> policy checks in allowed keys.

## `sources/base-system/openssh-portable/sshsig.h`
- **Purpose:** Public API for detached signature operations and signer policy checks.
- **Important symbols/config:** `sshsig_signb/verifyb`, `sshsig_sign_fd/verify_fd`, armor helpers, allowed-keys helpers, signer callback typedef.
- **Dependencies/integration:** Consumed by CLI tools and possibly server/admin utilities.
- **Risks:** Caller must pass correct namespace and verify time; misuse weakens trust model.
- **Study notes:** API cleanly separates cryptographic validity from signer authorization (allowed keys).

## `sources/base-system/openssh-portable/sshtty.c`
- **Purpose:** Local terminal raw-mode entry/exit utilities.
- **Important symbols/config:** static `_saved_tio`, `_in_raw_mode`; functions `enter_raw_mode`, `leave_raw_mode`, `get_saved_tio`.
- **Dependencies:** `termios` on stdin file descriptor.
- **Integration role:** Client interactive session I/O mode switching.
- **Risks:** Non-nestable global state; assumes stdin is tty-like; failure paths are best-effort with optional quiet mode.
- **Study notes:** Check signal/exit paths elsewhere to confirm `leave_raw_mode` is always reached.

## `sources/base-system/openssh-portable/survey.sh.in`
- **Purpose:** Build-time diagnostic script template producing environment/config survey output.
- **Important symbols/config:** Autoconf substitutions (`@CC@`, `@CPPFLAGS@`, etc.), emits `ssh -V`, configure invocation, uname/oslevel, compiler versions, preprocessor defines, `config.h` macros.
- **Dependencies:** shell tools (`awk`, `sed`, `egrep`, compiler/cpp, `uname`, optional `oslevel`).
- **Integration role:** Support/debug artifact for portability issue reporting.
- **Risks:** Leaks potentially sensitive build environment details; command availability varies by platform.
- **Study notes:** Output format uses blank-line separators and simple key labels for easy parsing by humans/scripts.

## `sources/base-system/openssh-portable/ttymodes.c`
- **Purpose:** SSH2 terminal-mode wire encoding/decoding between local `termios` and protocol opcodes.
- **Important symbols/config:** `TTY_OP_END`, `TTY_OP_ISPEED/OSPEED`, `speed_to_baud`, `baud_to_speed`, `special_char_encode/decode`, `ssh_tty_make_modes`, `ssh_tty_parse_modes`; includes opcode table via `ttymodes.h`.
- **Dependencies:** `sshbuf`, packet APIs (`sshpkt_*`), `termios`, compatibility flags (`SSH_BUG_UTF8TTYMODE`).
- **Integration role:** Client sends tty mode blob in session requests; server applies decoded settings to PTY.
- **Risks:** Unknown opcode handling must preserve forward compatibility; incorrect parse/apply can break interactive UX or security assumptions around tty behavior.
- **Study notes:** Understand macro-inclusion pattern (`TTYCHAR`/`TTYMODE`) to avoid duplicated mapping logic.

## `sources/base-system/openssh-portable/ttymodes.h`
- **Purpose:** Declarative opcode table for tty characters/flags used by `ttymodes.c`.
- **Important symbols/config:** `TTYCHAR(name, opcode)` and `TTYMODE(flag, field, opcode)` entries, with many `#ifdef` feature guards.
- **Dependencies:** Intended for controlled inclusion by `ttymodes.c` only.
- **Integration role:** Single source of truth for SSH opcode <-> termios mapping.
- **Risks:** Opcode drift or macro misuse can silently desync encode/decode behavior.
- **Study notes:** Treat as data table; changes require protocol/backward-compat review.

## `sources/base-system/openssh-portable/uidswap.c`
- **Purpose:** Privilege transitions: temporary drop/restore and permanent UID/GID drop.
- **Important symbols/config:** `temporarily_use_uid`, `restore_uid`, `permanently_set_uid`; saved-ID path via `_POSIX_SAVED_IDS` and fallback path; group snapshot caching per target UID.
- **Dependencies:** `set{e,res}{u,g}id`, `setgroups/initgroups/getgroups`, passwd/group DB, fatal logging.
- **Integration role:** Used by privileged sshd code paths that must perform unprivileged file/user operations safely.
- **Risks:** High-impact security code; nesting assumptions (`temporarily_use_uid` non-nestable), platform quirks (Cygwin, Apple group behavior), and restoration checks are critical.
- **Study notes:** Audit all callers for balanced drop/restore and for operations that must happen only under privileged or unprivileged state.

## `sources/base-system/openssh-portable/uidswap.h`
- **Purpose:** Public interface for UID/GID swapping operations.
- **Important symbols/config:** Declares temporary and permanent privilege-change APIs.
- **Dependencies/integration:** Included by sshd/session/auth components doing privilege separation chores.
- **Risks:** Minimal in header; semantic misuse at call sites is the real risk.
- **Study notes:** Pair with privilege-separation architecture docs/code for full security context.

## `sources/base-system/openssh-portable/umac.c`
- **Purpose:** UMAC MAC implementation (RFC4418-era) including key derivation, NH/UHASH layers, and final PDF/AES mask.
- **Important symbols/config:** `UMAC_OUTPUT_LEN` compile-time size (4/8/12/16), `kdf`, `pdf_gen_xor`, NH/Poly/IP hash pipeline, `umac_new/update/final/delete`; OpenSSL vs builtin Rijndael backend via `WITH_OPENSSL`.
- **Dependencies:** endian helpers (`get_u32*`/`put_u32*`), AES backend, `xmalloc`, explicit zeroing.
- **Integration role:** Cryptographic primitive used by SSH MAC layer variants requiring UMAC tags.
- **Risks:** File itself documents limitations: incorrect behavior for messages >16MB in this implementation, alignment assumptions in some modes, heavy pointer casting/alignment sensitivity.
- **Study notes:** Focus on dataflow: message -> NH -> (optional poly) -> IP -> xor PRF(nonce); verify caller-side nonce discipline and message-size constraints.

## `sources/base-system/openssh-portable/umac.h`
- **Purpose:** Public opaque API for UMAC context lifecycle and streaming updates, plus UMAC-128 aliases.
- **Important symbols/config:** `umac_new/update/final/delete`, and parallel `umac128_*` API mapped elsewhere.
- **Dependencies/integration:** Used by packet/MAC code; implementation hidden in `umac.c` and `umac128.c`.
- **Risks:** Historical comments warn about implementation caveats; callers must respect nonce/tag usage requirements.
- **Study notes:** API is intentionally small; most complexity is internal.

## `sources/base-system/openssh-portable/umac128.c`
- **Purpose:** Builds 128-bit UMAC variant by macro-specializing and re-including `umac.c`.
- **Important symbols/config:** `#define UMAC_OUTPUT_LEN 16` and symbol remapping (`umac_*` -> `umac128_*`) before including `umac.c`.
- **Dependencies:** Direct textual inclusion of `umac.c`.
- **Integration role:** Reuses same implementation to expose separate 128-bit API symbols.
- **Risks:** Macro-include technique can be brittle for tooling/debugging and duplicate-code maintenance.
- **Study notes:** Confirm build system compiles both `umac.c` and `umac128.c` intentionally for multiple tag sizes.

## `sources/base-system/openssh-portable/utf8.c`
- **Purpose:** Multibyte-safe formatted output helpers that sanitize unsafe/unprintable sequences for terminal output.
- **Important symbols/config:** `vasnmprintf` core engine, `snmprintf/asmprintf/fmprintf/mprintf`, locale helper `msetlocale`, `dangerous_locale` heuristic, `grow_dst` reallocator.
- **Dependencies:** locale/multibyte libc (`nl_langinfo`, `mbtowc`, `wcwidth`, `setlocale`), optional `vis()` escaping.
- **Integration role:** Safer user-visible text formatting where untrusted content could hit terminals.
- **Risks:** Locale-dependent behavior is subtle; Turkish locale workaround deliberately forces fallback locale in some cases.
- **Study notes:** Key policy: in non-UTF-8/ASCII-like locales, parsing may abort rather than attempt unsafe recovery.

## `sources/base-system/openssh-portable/utf8.h`
- **Purpose:** Declarations for multibyte-safe print/format APIs.
- **Important symbols/config:** prototypes with `printf` format attributes, `msetlocale`.
- **Dependencies/integration:** Used by UI/logging/output code paths that need safer formatting.
- **Risks:** Caller must interpret return values correctly (`-1` can indicate truncation/invalid output conditions).
- **Study notes:** Understand difference from libc `snprintf` semantics due width-limiting behavior.

## `sources/base-system/openssh-portable/version.h`
- **Purpose:** Defines OpenSSH version/release strings compiled into binaries.
- **Important symbols/config:** `SSH_VERSION "OpenSSH_10.3"`, `SSH_PORTABLE "p1"`, `SSH_RELEASE`.
- **Dependencies/integration:** Referenced by version reporting (`ssh -V`) and packaging metadata.
- **Risks:** Mismatch here affects user-visible versioning and compatibility reporting.
- **Study notes:** Portable suffix (`p1`) distinguishes upstream portable release from OpenBSD base tag.

## `sources/base-system/openssh-portable/xmalloc.c`
- **Purpose:** Fatal-on-failure allocation wrappers and safe formatted string allocators.
- **Important symbols/config:** `xmalloc`, `xcalloc` (with overflow guard), `xreallocarray`, `xrecallocarray`, `xstrdup`, `xasprintf/xvasprintf`; OpenBSD `malloc_options="S"`.
- **Dependencies:** libc allocators plus OpenBSD `reallocarray/recallocarray`, logging fatal path.
- **Integration role:** Foundation utility used across codebase to avoid repetitive allocation checks.
- **Risks:** Behavior is process-fatal on OOM/invalid sizes by design; callers must not rely on recoverable allocation errors.
- **Study notes:** Centralizes integer-overflow checks and consistent OOM messaging.

## `sources/base-system/openssh-portable/xmalloc.h`
- **Purpose:** Declarations for safe allocation wrappers.
- **Important symbols/config:** function prototypes + GCC-style format/non-null attributes for `xasprintf/xvasprintf`.
- **Dependencies/integration:** Included almost everywhere in portable code.
- **Risks:** None beyond global dependency footprint.
- **Study notes:** Attributes help catch misuse at compile time; keep signatures in sync with `xmalloc.c`.

