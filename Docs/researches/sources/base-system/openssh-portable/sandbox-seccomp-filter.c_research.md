# Research: sources/base-system/openssh-portable/sandbox-seccomp-filter.c

Source group: `group-004264-9fe7a6cc1f51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/readconf.c`
- **Purpose:** Core OpenSSH client config parser/normalizer for `ssh_config` and command-line style options; implements `Host`, `Match`, `Include`, option precedence, defaults, and config dumping.
- **Important symbols/config:** `OpCodes` + `keywords[]` token map; `process_config_line_depth()` main dispatcher; `match_cfg_line()` (criteria incl. `exec`, `localnetwork`, `final`); `read_config_file_depth()` include recursion (`READCONF_MAX_DEPTH=16`); `initialize_options()`, `fill_default_options()`, `free_options()`; forwarding/jump parsers (`parse_forward()`, `parse_jump()`).
- **Dependencies:** `match.*`, `kex/mac/cipher/sshkey`, digest/proposal code, globbing, passwd/network syscalls, and OpenSSH utility alloc/array helpers.
- **Integration role:** Central config pipeline for client-side tools; transforms raw directives into a fully-resolved `Options` struct consumed later by connection/auth/session code.
- **Risks:** Large switch-based parser is easy to regress; mixed semantics (`first-set-wins` with explicit exceptions like `SendEnv` append/remove); `Match exec` shells out (security-sensitive expansion path); include recursion and permission checks must remain correct.
- **Study notes:** Read in lifecycle order: `initialize_options` → `read/process` (possibly multi-pass via `want_final_pass`) → `fill_default_options` → optional `dump_client_config` → `free_options`.

## `sources/base-system/openssh-portable/readconf.h`
- **Purpose:** Public interface and data model for client config handling.
- **Important symbols/config:** `Options` struct (all parsed/defaulted client settings), option/state enums/constants (`SSHCONF_*`, `SSH_UPDATE_HOSTKEYS_*`, `SSH_STRICT_HOSTKEY_*`, request/session/pubkey modes), parser/dumper APIs.
- **Dependencies:** `Forward`, `sshkey`, logging/syslog enums, Unix socket path sizing (`PATH_MAX_SUN`).
- **Integration role:** Contract between parser (`readconf.c`) and consumers (`ssh`, `scp`, etc.) for option storage and behavior flags.
- **Risks:** Heavy sentinel usage (`-1`, `NULL`, `"none"`) requires strict init/default discipline; struct changes must stay synchronized with init/free/print code.
- **Study notes:** Map each `Options` field to its directive in `readconf.c` to understand precedence and defaulting behavior.

## `sources/base-system/openssh-portable/readpass.c`
- **Purpose:** Passphrase/confirmation input abstraction across TTY and GUI askpass helpers.
- **Important symbols/config:** `read_passphrase()`, `ssh_askpass()`, `ask_permission()`, notification helpers `notify_start()/notify_complete()`; env controls `DISPLAY`, `WAYLAND_DISPLAY`, `SSH_ASKPASS`, `SSH_ASKPASS_REQUIRE`.
- **Dependencies:** `readpassphrase(3)`, fork/exec/wait, signal handling, OpenSSH logging/memory helpers.
- **Integration role:** Used by auth/key paths requiring secret or confirmation input without exposing plaintext in logs.
- **Risks:** Behavior differences by environment/flags can be subtle; failures often return empty string vs `NULL` depending on flags; askpass path comes from environment.
- **Study notes:** Build a flag/environment decision table for `RP_USE_ASKPASS`, `RP_ALLOW_STDIN`, `RP_ALLOW_EOF`, `RP_ASK_PERMISSION`.

## `sources/base-system/openssh-portable/rijndael.c`
- **Purpose:** Table-based AES (Rijndael) key expansion and block encryption implementation.
- **Important symbols/config:** `Te0..Te3` T-tables, `rcon`, `GETU32/PUTU32`, `rijndaelKeySetupEnc()`, `rijndaelEncrypt()`; decryption code/tables are compiled out (`#if 0`).
- **Dependencies:** `rijndael.h` types/prototypes only; standalone crypto core.
- **Integration role:** Low-level primitive used by higher OpenSSH cipher wrappers (not shown here) for AES operations.
- **Risks:** T-table AES is fast but traditionally more side-channel-sensitive than constant-time/hardware paths; custom integer typedef assumptions matter for portability.
- **Study notes:** Track supported key sizes (128/192/256 → 10/12/14 rounds) and note that this file currently exposes encryption path only.

## `sources/base-system/openssh-portable/rijndael.h`
- **Purpose:** Header for private Rijndael/AES implementation API and context struct.
- **Important symbols/config:** `AES_MAXKEYBITS/BYTES`, `AES_MAXROUNDS`, `u8/u16/u32`, `rijndael_ctx` (`ek`, `dk`, `Nr`, `decrypt`), function prototypes.
- **Dependencies:** Consumers in cipher layer; assumes C integer widths.
- **Integration role:** Interface boundary between AES core and OpenSSH cipher glue.
- **Risks:** Type/size assumptions on `unsigned int`; `dk` remains in struct even though decryption core in `rijndael.c` is disabled here.
- **Study notes:** Verify where `rijndael_set_key/encrypt/decrypt` wrappers are implemented to understand complete call flow.

## `sources/base-system/openssh-portable/sandbox-capsicum.c`
- **Purpose:** FreeBSD Capsicum sandbox backend for privsep child.
- **Important symbols/config:** `ssh_sandbox_init()`, `ssh_sandbox_child()`, fd rights restriction (`cap_rights_limit`) for stdio + monitor fds, `cap_enter()`, zeroed `RLIMIT_*`.
- **Dependencies:** Capsicum APIs, monitor IPC fds, optional `capsicum_helpers` timezone caching.
- **Integration role:** Implements `ssh-sandbox.h` backend selected at build time for Capsicum systems.
- **Risks:** `ENOSYS` paths effectively degrade enforcement; rights model must match runtime fd usage exactly or auth child may fail.
- **Study notes:** Compare allowed fd rights with monitor protocol operations to validate least-privilege correctness.

## `sources/base-system/openssh-portable/sandbox-darwin.c`
- **Purpose:** macOS sandbox backend using `sandbox_init()` plus rlimit hardening.
- **Important symbols/config:** `kSBXProfilePureComputation`, then `RLIMIT_FSIZE/NOFILE/NPROC` set to zero.
- **Dependencies:** Apple sandbox API and generic sandbox interface.
- **Integration role:** Darwin-specific implementation of common sandbox hooks.
- **Risks:** Documented profile still allows sockets; security relies on additional rlimit shutdown; failures are fatal.
- **Study notes:** Good file to compare with other backends for common minimum guarantees vs platform extras.

## `sources/base-system/openssh-portable/sandbox-null.c`
- **Purpose:** No-op sandbox backend for platforms/configurations without real sandboxing.
- **Important symbols/config:** Allocating stub context in `ssh_sandbox_init()`, empty `ssh_sandbox_child()`.
- **Dependencies:** Only common sandbox interface/log/xmalloc scaffolding.
- **Integration role:** Compatibility fallback that keeps API uniform.
- **Risks:** No isolation; compromise impact depends solely on other defenses (privsep, pledge-like controls elsewhere, etc.).
- **Study notes:** Treat as baseline behavior when evaluating platform security posture.

## `sources/base-system/openssh-portable/sandbox-rlimit.c`
- **Purpose:** Minimal generic sandbox via resource limits only.
- **Important symbols/config:** `ssh_sandbox_child()` sets `RLIMIT_FSIZE`, `RLIMIT_NOFILE`, optional `RLIMIT_NPROC` to zero; compile-time skip macros.
- **Dependencies:** `setrlimit` and build-time feature macros.
- **Integration role:** Lightweight fallback backend between null and stronger syscall-capability sandboxes.
- **Risks:** Restricts some abuse but does not filter syscalls or filesystem namespace access already available via open fds.
- **Study notes:** Check which `SANDBOX_SKIP_*` macros are enabled in target builds to know actual enforcement.

## `sources/base-system/openssh-portable/sandbox-seccomp-filter.c`
- **Purpose:** Linux seccomp-BPF pre-auth sandbox with explicit syscall allow/deny policy.
- **Important symbols/config:** BPF helper macros (`SC_ALLOW`, `SC_DENY`, arg-mask helpers), special handlers for `futex`, `mmap`, `setsockopt`, `preauth_insns[]`, `preauth_program`, `PR_SET_NO_NEW_PRIVS` + `PR_SET_SECCOMP`.
- **Dependencies:** Linux syscall/audit/seccomp headers, arch-specific syscall numbers, optional debug SIGSYS trap path.
- **Integration role:** Primary strong sandbox backend for Linux privsep child.
- **Risks:** Policy drift across kernel/libc/arch variants can cause hard failures (default kill); missing syscall allowance breaks auth paths; debug mode is explicitly unsafe for production.
- **Study notes:** Audit the filter by architecture and kernel generation (e.g., time64 syscalls), and validate with runtime tracing/audit logs.

## `sources/base-system/openssh-portable/sandbox-solaris.c`
- **Purpose:** Solaris privilege-set sandbox backend.
- **Important symbols/config:** `solaris_basic_privset()` baseline then `priv_delset()` reductions; apply with `setppriv()` to permitted/limit/inheritable sets.
- **Dependencies:** Solaris privilege APIs and `USE_SOLARIS_PRIVS` build configuration.
- **Integration role:** Solaris-specific least-privilege implementation of sandbox interface.
- **Risks:** Conditional privilege names vary by OS version; init failures return `NULL` and require caller handling; effectiveness tied to correctness of retained privilege set.
- **Study notes:** Verify exact remaining privileges after pruning on target Solaris release.

## `sources/base-system/openssh-portable/scp.1`
- **Purpose:** User manual for `scp`, including protocol behavior, options, caveats, and ssh-config passthrough.
- **Important symbols/config:** Documents SFTP-default transfer model, legacy SCP via `-O`, remote copy modes (`-3` default relay, `-R` direct), strict filename checking toggle `-T`, and long `-o` option pass-through list.
- **Dependencies:** Operationally coupled to `ssh(1)`, `sftp(1)`, and `ssh_config(5)` semantics.
- **Integration role:** Canonical user-facing contract; should track CLI and config parser behavior.
- **Risks:** Legacy SCP mode requires remote shell globbing/quoting (explicit caveat); `-T` lowers filename safety guarantees.
- **Study notes:** Cross-check documented pass-through options against current `readconf.c` keyword support to catch doc/code drift.

