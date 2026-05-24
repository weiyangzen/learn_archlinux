# Research: sources/base-system/openssh-portable/clientloop.c

Source group: `group-004257-1248e21b9c23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/clientloop.c`

- **Purpose**
  - Implements the SSH client interactive runtime loop after authentication: poll loop, packet dispatch, channel I/O, signal handling, escape commands, keepalives, rekey triggers, and teardown.
  - Also handles client-side channel-open requests from server (X11, agent, forwarded TCP/streamlocal, tun) and hostkey update workflow (`hostkeys-00@openssh.com`).

- **Important symbols / configuration**
  - Global state: `quit_pending`, `session_closed`, `exit_status`, `need_rekeying`, `session_ident`, `control_persist_exit_time`, `x11_refuse_time`.
  - Signal flags: `received_window_change_signal`, `siginfo_received`, `received_signal`.
  - Keepalive: `schedule_server_alive_check()`, `server_alive_check()`, `options.server_alive_interval`, `options.server_alive_count_max`.
  - Keystroke obfuscation: `obfuscate_keystroke_timing()`, `send_chaff()`, `options.obscure_keystroke_timing_interval`.
  - Escape handling: `process_escapes()` with commands (`~.`, `~^Z`, `~C`, `~R`, `~V/~v`, `~&`, etc.).
  - Hostkeys update path: `client_input_hostkeys()`, `client_global_hostkeys_prove_confirm()`, `update_known_hosts()`, `can_update_hostkeys()`.
  - Security hardening: dynamic `pledge()` tightening via `client_repledge()`.

- **Dependencies**
  - Core protocol/packet subsystems: `packet.h`, `dispatch.h`, `kex.h`, `sshbuf.h`.
  - Channel subsystem heavily used (`channels.h`) for forwarding, filtering, cleanup, and poll prep.
  - Host key and known_hosts handling: `sshkey.h`, `hostfile.h`.
  - TTY/raw mode helpers: `sshpty.h`, signal APIs, `poll/ppoll`.
  - Runtime config from global `Options options`.

- **Integration role**
  - Central event loop glue between transport (packet I/O), session/channel logic, and user UX (tty, escapes).
  - Coordinates advanced client features: multiplexing, ControlPersist timeout exit behavior, port-forward commandline edits, update-hostkeys trust-on-update.
  - Dispatch table initialization (`client_init_dispatch`) is key entrypoint for SSH2 message handling on client side.

- **Risks**
  - Large amount of mutable global/static state; subtle ordering bugs possible across signals, poll, and channel lifecycle.
  - Hostkeys update logic is security-sensitive; errors in matching/removal checks could corrupt or weaken known_hosts trust state.
  - Escape command handling + mux behavior has many conditionals; regression risk for backgrounding/suspend/raw-mode restore.
  - `system()`/`popen()` xauth interactions depend on external tools and environment correctness.

- **Study notes**
  - Read in this order: `client_loop()` main while-loop -> `client_wait_until_can_do_something()` -> dispatch callbacks (`client_input_*`).
  - For security behavior, follow `client_input_hostkeys()` end-to-end with `hostkeys_update_ctx`.
  - For UX behavior, trace `process_escapes()` plus `client_suspend_self()` and raw-mode transitions.

---

## FILE: `sources/base-system/openssh-portable/clientloop.h`

- **Purpose**
  - Public interface for client session loop and related helpers used by other client-side modules.

- **Important symbols / configuration**
  - APIs: `client_loop`, `client_x11_get_proto`, `client_session2_setup`, `client_request_tun_fwd`, `client_stop_mux`.
  - Escape filter API: `client_new_escape_filter_ctx`, `client_filter_cleanup`, `client_simple_escape_filter`.
  - Global-request callback type: `global_confirm_cb`, registrar `client_register_global_confirm`.
  - Channel confirm policy enum: `CONFIRM_WARN`, `CONFIRM_CLOSE`, `CONFIRM_TTY`.
  - Multiplex protocol constants: `SSHMUX_VER`, `SSHMUX_COMMAND_*`.

- **Dependencies**
  - Forward declarations for `struct ssh`, `Channel`, `sshbuf`, and `channel_open_fn`.

- **Integration role**
  - Contract layer tying `clientloop.c` to mux client/server code and session setup codepaths.

- **Risks**
  - `SSHMUX_VER` and command IDs must remain in sync with mux protocol implementation; mismatch breaks control socket interoperability.

- **Study notes**
  - Treat this header as map of external touchpoints; cross-check each symbol’s implementation in `clientloop.c` or mux files.

---

## FILE: `sources/base-system/openssh-portable/compat.c`

- **Purpose**
  - Computes per-peer compatibility bug flags from remote banner and adjusts algorithm proposals accordingly.

- **Important symbols / configuration**
  - `compat_banner(struct ssh *, const char *version)`: pattern table mapping banners to `SSH_BUG_*` bitmask.
  - `compat_kex_proposal(struct ssh *, const char *p)`: deny-lists KEX methods for peers with known bugs (`SSH_BUG_CURVE25519PAD`, `SSH_OLD_DHGEX`).
  - Uses `match_pattern_list()` and `match_filter_denylist()` for pattern and algorithm filtering.

- **Dependencies**
  - `compat.h` flags, `packet.h` (`struct ssh->compat`), logging, pattern-match helpers.

- **Integration role**
  - Early handshake/negotiation compatibility shim that prevents interop failures with legacy/broken SSH implementations.
  - Feeds downstream behavior checks (e.g., rekey support, signature quirks) in runtime modules like `clientloop.c`.

- **Risks**
  - Pattern table drift: stale/overbroad patterns can either weaken security (unneeded compatibility relaxations) or break interop.
  - Fatal on empty KEX set after filtering; config + compat interactions can hard-fail connection.

- **Study notes**
  - Audit `check[]` ordering carefully; first match wins.
  - Compare flags here with all `if (ssh->compat & ...)` checks across codebase.

---

## FILE: `sources/base-system/openssh-portable/compat.h`

- **Purpose**
  - Defines compatibility bug bit flags and declarations for compat helpers.

- **Important symbols / configuration**
  - Bitmask constants like `SSH_BUG_NOREKEY`, `SSH_BUG_SIGTYPE`, `SSH_BUG_HOSTKEYS`, `SSH_NEW_OPENSSH`, etc.
  - Function declarations: `compat_banner`, `compat_kex_proposal`.

- **Dependencies**
  - Used by handshake/session code to branch around peer-specific protocol bugs.

- **Integration role**
  - Shared ABI for compatibility policy between banner parser and all runtime decision points.

- **Risks**
  - Bit reuse/change must be coordinated globally; accidental overlap would cause incorrect behavior branches.

- **Study notes**
  - Keep this file synchronized with `compat.c` table usage and any protocol conditionals elsewhere.

---

## FILE: `sources/base-system/openssh-portable/config.guess`

- **Purpose**
  - GNU autotools helper to guess build system canonical triplet from host runtime (`uname`, optional compiler probes, heuristics).

- **Important symbols / configuration**
  - `timestamp='2022-09-17'`.
  - Key flow: parse CLI flags -> collect `UNAME_*` -> optional `set_cc_for_build()` temp compile tests -> huge case mapping to `GUESS`.
  - Fallback path compiles/runs probe C program when uname mapping fails.

- **Dependencies**
  - POSIX-ish `/bin/sh`, `uname`, `sed`, `grep`, `awk`, `mktemp`, optional compiler toolchain.

- **Integration role**
  - Build configuration bootstrap input to `configure`/autoconf platform canonicalization chain.

- **Risks**
  - Stale script date may miss newer architectures/OS variants.
  - Complex shell portability code can fail on constrained environments (missing tools, unusual shell semantics).
  - Temporary directory/compile probing adds environmental fragility.

- **Study notes**
  - For platform bring-up issues, first inspect case branch for your `uname` tuple, then fallback probe behavior.
  - If new platform unsupported, upstream sync of `config.guess`/`config.sub` is usually the fix.

---

## FILE: `sources/base-system/openssh-portable/config.sub`

- **Purpose**
  - GNU autotools canonicalizer/validator for config triplets and aliases (`CPU[-VENDOR][-KERNEL-OS]`).

- **Important symbols / configuration**
  - `timestamp='2022-09-17'`.
  - Parsing pipeline: split input components -> normalize shorthand/aliases -> validate CPU/vendor/OS/kernel combinations -> emit canonical form.
  - Large alias tables for CPUs, vendors, OS names, and kernel-libc forms (e.g., `linux-musl`, `linux-gnu`, `nto-qnx`).

- **Dependencies**
  - Portable `/bin/sh` plus common text tools (`sed`).

- **Integration role**
  - Normalization gate used by `configure`; ensures consistent target tuples regardless of user alias input.

- **Risks**
  - Same staleness concern as `config.guess`; unknown new CPU/OS names fail hard.
  - Incorrect normalization can silently steer build logic to wrong target.

- **Study notes**
  - Debug invalid target errors by tracing: input split -> `basic_machine/basic_os` rewrite -> CPU/vendor normalization -> OS/kernel validation.
  - Update in lockstep with `config.guess` when refreshing GNU config scripts.

