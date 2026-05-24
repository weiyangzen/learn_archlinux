# Research: sources/base-system/openssh-portable/sshbuf-getput-crypto.c

Source group: `group-004271-a17acb80bbee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/sshbuf-getput-basic.c`
- **Purpose:** Core `sshbuf` serialization/deserialization helpers for primitive integers, SSH wire strings (`u32 len + bytes`), C strings, bignum byte encoding, direct peeking/poking, and nul-terminated extraction.
- **Important symbols/config:** `sshbuf_get/put_*`, `sshbuf_peek_*`, `sshbuf_poke_*`, `sshbuf_get/put_string*`, `sshbuf_froms`, `sshbuf_put_bignum2_bytes`, `sshbuf_get_bignum2_bytes_direct`; limits via `SSHBUF_SIZE_MAX` and `SSHBUF_MAX_BIGNUM`.
- **Dependencies:** `sshbuf` core API (`reserve/consume/ptr/len/mutable_ptr/find`), endian macros `PEEK_U*`/`POKE_U*`, and `ssherr.h` error codes.
- **Integration role:** This is the main wire-format adapter used across packet parsing/building in client/server/auth/kex paths.
- **Risks:** Safety is mostly good (overflow checks, size caps), but error-style inconsistency exists: `sshbuf_get_cstring()` returns `-1` instead of propagating `r` from `sshbuf_skip_string()`, which can lose precise error semantics.
- **Study notes:** Pay attention to “direct” APIs returning pointers into internal buffer lifetime; callers must not mutate buffer before consuming the pointer.

### `sources/base-system/openssh-portable/sshbuf-getput-crypto.c`
- **Purpose:** OpenSSL-backed conversions between `sshbuf` wire types and crypto objects (`BIGNUM`, `EC_POINT`, `EC_KEY`).
- **Important symbols/config:** Built under `WITH_OPENSSL`; EC parts gated by `OPENSSL_HAS_ECC`; functions include `sshbuf_get/put_bignum2`, `sshbuf_get/put_ec`, `sshbuf_get/put_eckey`, `sshbuf_put_ec_pkey`.
- **Dependencies:** OpenSSL BN/EC APIs, plus basic `sshbuf` string and bignum-byte helpers.
- **Integration role:** Bridges protocol fields to libcrypto structures used in host/user key handling and key exchange.
- **Risks:** Strict format checks prevent malformed EC points/negative bignums; several `/* XXX assumption */` mappings collapse libcrypto failures into generic format/allocation errors.
- **Study notes:** Compare with non-crypto bignum byte helpers in `sshbuf-getput-basic.c` to understand validation split (wire-level vs object-level).

### `sources/base-system/openssh-portable/sshbuf-io.c`
- **Purpose:** File descriptor/path I/O wrappers for `sshbuf` load/write.
- **Important symbols/config:** `sshbuf_load_fd`, `sshbuf_load_file`, `sshbuf_write_file`; size bound checks against `SSHBUF_SIZE_MAX`.
- **Dependencies:** `atomicio`, POSIX I/O (`read/open/close/fstat`), `sshbuf_put`.
- **Integration role:** Used where OpenSSH imports/exports complete blobs (keys, configs, helper files).
- **Risks:** `sshbuf_write_file` uses mode `0644` (subject to `umask`), so secrecy depends on caller environment; load path checks for file change (`SSH_ERR_FILE_CHANGED`) on regular files.
- **Study notes:** `atomicio(read,...) == 0` with `errno==EPIPE` treated as EOF-like break; worth remembering when debugging unusual fd sources.

### `sources/base-system/openssh-portable/sshbuf-misc.c`
- **Purpose:** Utility layer around `sshbuf`: dumps, hex/base64 encode-decode, comparisons, search, and fd reads.
- **Important symbols/config:** `sshbuf_dump*`, `sshbuf_dtob16/b16tod`, `sshbuf_dtob64/b64tod`, `sshbuf_dtourlb64`, `sshbuf_dup_string`, `sshbuf_cmp`, `sshbuf_equals`, `sshbuf_find`, `sshbuf_read`.
- **Dependencies:** resolver base64 helpers (`b64_ntop/b64_pton`), `timingsafe_bcmp`, `memmem`, `freezero`.
- **Integration role:** General-purpose diagnostics and conversion utilities reused by key/packet/logging paths.
- **Risks:** `sshbuf_equals()` uses `memcmp` (not timing-safe) unlike `sshbuf_cmp`; acceptable for equality utility but not for secret-constant-time comparisons.
- **Study notes:** `sshbuf_read()` reserves maxlen then shrinks via `sshbuf_consume_end`; this reserve-then-adjust pattern appears elsewhere in buffer code.

### `sources/base-system/openssh-portable/sshbuf.c`
- **Purpose:** Implementation of `sshbuf` object: allocation, growth, slicing via offsets, parent/child reference model, consume/pack semantics, and sanity enforcement.
- **Important symbols/config:** `struct sshbuf` fields (`d/cd/off/size/max_size/alloc/readonly/refcount/parent`), `sshbuf_check_sanity`, `sshbuf_maybe_pack`, `sshbuf_allocate/reserve/consume`.
- **Dependencies:** `misc.h` memory helpers (`recallocarray`, `freezero`), signals for hard-fail (`raise(SIGSEGV)`), constants from `sshbuf.h`.
- **Integration role:** Foundational buffering primitive used by packet framing, auth exchange, key serialization, and many helper modules.
- **Risks:** Corruption handling is intentionally fatal (`SIGSEGV`) to avoid unsafe recovery; callers must respect readonly/refcount constraints or get `SSH_ERR_BUFFER_READ_ONLY`.
- **Study notes:** Understand `off/size/alloc` invariants first; many higher-level helpers rely on these semantics for zero-copy peeks and child-buffer views.

### `sources/base-system/openssh-portable/sshbuf.h`
- **Purpose:** Public and semi-internal API contract for `sshbuf`.
- **Important symbols/config:** hard limits (`SSHBUF_SIZE_MAX`, `SSHBUF_MAX_BIGNUM`, `SSHBUF_MAX_ECPOINT`), full get/put/peek/poke API, load/write/read APIs, endian macros.
- **Dependencies:** optional OpenSSL type exposure under `WITH_OPENSSL`; internal debug/abort toggles under `SSHBUF_INTERNAL`.
- **Integration role:** Central header shared across OpenSSH subsystems; effectively defines canonical SSH wire-value helpers.
- **Risks:** Consumers can misuse “direct” pointer-returning APIs if they don’t respect lifetime; header documents this but enforcement is by convention.
- **Study notes:** `SSHBUF_INTERNAL` section is useful for tests and internals; public users should avoid relying on those symbols.

### `sources/base-system/openssh-portable/sshconnect.c`
- **Purpose:** SSH client connection establishment and host-key trust policy enforcement before/around authentication.
- **Important symbols/config:** proxy paths (`ProxyCommand`, `ProxyUseFdpass`), direct connect/retry logic, bind address/interface support, hostkey verification flow (`check_host_key`, `verify_host_key`), `KnownHostsCommand` integration, MITM downgrade protections.
- **Dependencies:** socket/address APIs, known_hosts loaders, DNS SSHFP verification, key fingerprinting, packet connection setup, global `Options`.
- **Integration role:** Front-door client trust and transport bootstrap; feeds `ssh_kex2()` and `ssh_userauth2()`.
- **Risks:** Complex policy matrix (`StrictHostKeyChecking`, `CheckHostIP`, cert fallback, proxy/no-ip cases) is error-prone to modify; behavior changes can silently weaken trust controls.
- **Study notes:** Start from `ssh_connect()` and `verify_host_key()` call chains; `HOST_NEW/HOST_CHANGED/HOST_REVOKED` branches are the critical security logic.

### `sources/base-system/openssh-portable/sshconnect.h`
- **Purpose:** Client-side connection/auth interface definitions and shared connection-expansion context.
- **Important symbols/config:** `Sensitive`, `ssh_conn_info`, percent-expansion macros `DEFAULT_CLIENT_PERCENT_EXPAND_ARGS*`, function prototypes for connect/kex/auth/hostkey checks.
- **Dependencies:** consumed by `sshconnect.c`, `sshconnect2.c`, and kex/auth callers.
- **Integration role:** Contract layer linking transport setup, key exchange, user auth, and command expansions.
- **Risks:** Macro argument sets are easy to desynchronize with callers if fields evolve.
- **Study notes:** Treat `ssh_conn_info` as the source of truth for `%`-expansion inputs in commands like `KnownHostsCommand`.

### `sources/base-system/openssh-portable/sshconnect2.c`
- **Purpose:** SSHv2 client key exchange orchestration and multi-method user authentication state machine.
- **Important symbols/config:** `ssh_kex2`, hostkey algorithm reordering (`order_hostkeyalgs`), auth method table (`authmethods[]`), `Authctxt`, publickey pipeline (`pubkey_prepare`, `send_pubkey_test`, `sign_and_send_pubkey`), GSSAPI branches, hostbased/password/kbd-int handlers.
- **Dependencies:** packet codec (`sshpkt_*`), `sshbuf`, `sshkey`, agent APIs, config `Options`, dispatch framework, optional GSSAPI.
- **Integration role:** Executes client-side protocol phases after TCP/proxy connect; interacts tightly with server auth responses.
- **Risks:** Very stateful dispatch transitions and global/static auth method state (`current/supported/preferred`) can create subtle regressions; signature-alg negotiation fallback is security-sensitive.
- **Study notes:** Track one path end-to-end: `ssh_userauth2()` -> dispatch callbacks -> `userauth()` method selection; then deep-dive publickey signing/algorithm selection.

### `sources/base-system/openssh-portable/sshd-auth.c`
- **Purpose:** Privsep unprivileged authentication-phase daemon (`sshd-auth`) used after session process forks/execs it.
- **Important symbols/config:** receives state from monitor (`recv_privsep_state`), parses host public/cert keys, runs preauth kex (`do_ssh2_kex`) and `do_authentication2`, then returns keystate to monitor.
- **Dependencies:** monitor IPC (`mm_*`), ssh packet/kex/auth subsystems, sandbox/pledge, server config parsing.
- **Integration role:** Split-process architecture boundary: handles network/auth with reduced privilege and no direct host private keys.
- **Risks:** Must not be run directly (`-R` required); any mismatch between received hostkey arrays and config counts is fatal by design.
- **Study notes:** Compare with `sshd-session.c` to understand division of responsibility in the post-9.8 split daemon model.

### `sources/base-system/openssh-portable/sshd-debug.sh`
- **Purpose:** Developer helper script to run `sshd` with local build artifacts for `sshd-auth` and `sshd-session`.
- **Important symbols/config:** discovers executables in `sshd*/obj` or top dirs; appends `-oSshdAuthPath=... -oSshdSessionPath=...`; uses `exec`.
- **Dependencies:** POSIX shell tools; assumes build tree layout.
- **Integration role:** Debug ergonomics for split-daemon development so runtime uses WIP binaries, not installed system binaries.
- **Risks:** Path detection is simple and positional; unexpected directory layout can select wrong binary or fail.
- **Study notes:** Useful when validating auth/session split behavior without installing binaries system-wide.

### `sources/base-system/openssh-portable/sshd-session.c`
- **Purpose:** Main server-side session daemon entry (`sshd-session`): receives rexec state, holds sensitive host keys initially, performs preauth privsep split, and runs post-auth session lifecycle.
- **Important symbols/config:** `sensitive_data` (private/public/cert hostkeys), `pack/parse_hostkeys`, `privsep_preauth` (execs `sshd-auth`), `privsep_postauth`, `notify_hostkeys`, login grace timer/alarm, routing-domain handling.
- **Dependencies:** monitor IPC, packet/channel/session/auth subsystems, platform hooks, PAM/GSSAPI conditionals, config machinery.
- **Integration role:** Central orchestrator for accepted connections and post-auth session execution; coordinates with `sshd-auth` and monitor.
- **Risks:** Process model is complex (rexec + monitor + auth child + postauth child); fd choreography and signal/timer handling are high-risk areas for regressions.
- **Study notes:** Build a process-tree mental model first, then follow control flow from `main()` through `privsep_preauth()` to `do_authenticated()`.

