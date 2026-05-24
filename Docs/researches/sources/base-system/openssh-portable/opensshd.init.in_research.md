# Research: sources/base-system/openssh-portable/opensshd.init.in

Source group: `group-004262-9847423fa593`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/monitor.c`
- **Purpose:** Privileged monitor process for OpenSSH privsep; enforces a request/answer RPC boundary between unprivileged child and privileged parent during preauth and postauth.
- **Important symbols/configuration:** `mon_dispatch_proto20`, `mon_dispatch_postauth20`, `monitor_permit*()`, `monitor_read()`, `mm_answer_*` handlers, auth state globals (`authctxt`, `auth_method`, `key_blob*`, `session_id2`), `MON_*` flags (`MON_ONCE`, `MON_AUTHDECIDE`, `MON_PERMIT`).
- **Dependencies:** Heavy coupling to auth (`auth*.h`), key/KEX (`sshkey.h`, `kex.h`, `dh.h`), packet/state transfer (`packet.h`, `sshbuf.h`), PAM/GSSAPI/audit optional paths, session/pty/channels.
- **Integration role:** Core policy gate in privsep architecture: validates request sequencing, performs privileged actions (hostkey sign, user lookup, PAM, PTY ops), exports/imports packet state, and logs/auth accounting.
- **Risks:** Stateful protocol is fragile (incorrect permit toggling can open privilege boundary); many `fatal()` paths on malformed child input; global mutable auth/key state increases complexity; security-sensitive blob validation in `monitor_valid_*blob()` must remain exact.
- **Study notes:** Trace lifecycle: `monitor_child_preauth()` -> auth handlers -> `mm_get_keystate()`/`monitor_apply_keystate()` -> `monitor_child_postauth()`. Focus on `KEYALLOWED` + `KEYVERIFY` pairing and how `MON_ONCE` prevents replay.

### `sources/base-system/openssh-portable/monitor.h`
- **Purpose:** Public interface and protocol type IDs for monitor IPC.
- **Important symbols/configuration:** `enum monitor_reqtype`, `struct monitor` fd/pid fields, API (`monitor_init`, `monitor_child_*`, `mm_request_*`, `mm_get_keystate`).
- **Dependencies:** Shared by monitor and wrap layers; requires `ssh`, `sshbuf`, `kex`.
- **Integration role:** Contract header for monitor wire messages and monitor lifecycle.
- **Risks:** Request/answer numbering conventions are easy to break; enum edits must stay synchronized with all handlers and wrappers.
- **Study notes:** Check producer/consumer pairs in `monitor.c` and `monitor_wrap.c` for every enum entry.

### `sources/base-system/openssh-portable/monitor_fdpass.c`
- **Purpose:** SCM_RIGHTS fd passing over UNIX sockets for monitor/mux channels.
- **Important symbols/configuration:** `mm_send_fd()`, `mm_receive_fd()`, compile-time split for `msg_accrights` vs `msg_control`.
- **Dependencies:** `sendmsg/recvmsg`, `poll`, platform feature macros.
- **Integration role:** Enables privileged process to pass PTY/std{in,out,err} fds to unprivileged side and mux peers.
- **Risks:** Portability branches can fail silently on unusual libc/kernel combinations; strict “1-byte payload + fd” assumption.
- **Study notes:** Verify runtime behavior on target OS path (`HAVE_CONTROL_IN_MSGHDR` vs legacy path).

### `sources/base-system/openssh-portable/monitor_fdpass.h`
- **Purpose:** Minimal declarations for fd passing helpers.
- **Important symbols/configuration:** `mm_send_fd`, `mm_receive_fd`.
- **Dependencies:** Included by monitor and mux code.
- **Integration role:** Shared ABI surface for fd-passing utility.
- **Risks:** None beyond implementation mismatch.
- **Study notes:** Keep signatures stable for cross-module callsites.

### `sources/base-system/openssh-portable/monitor_wrap.c`
- **Purpose:** Unprivileged-side wrappers to call privileged monitor RPCs and decode responses.
- **Important symbols/configuration:** `mm_request_send/receive/expect`, `mm_*` wrappers (`mm_getpwnamallow`, `mm_auth_password`, `mm_sshkey_verify`, PAM/GSS wrappers), `mm_log_handler`, `mm_send_keystate`, channel option activation helpers.
- **Dependencies:** `monitor.h`, `monitor_fdpass.h`, auth/key/packet/channels/session layers, optional PAM/GSS/AUDIT.
- **Integration role:** Client stub layer for monitor protocol; keeps most sensitive operations in privileged side while exposing usable APIs to session/auth code.
- **Risks:** Serialization/deserialization must remain exact; option block transfer includes raw struct copy then string fixups (layout-sensitive); many fatal-on-parse errors.
- **Study notes:** Pair each wrapper with corresponding `mm_answer_*` handler in `monitor.c`; inspect `mm_decode_activate_server_options()` for Match-time option propagation.

### `sources/base-system/openssh-portable/monitor_wrap.h`
- **Purpose:** Declarations and constants for monitor wrapper API.
- **Important symbols/configuration:** `MONITOR_MAX_MSGLEN`, `MONITOR_MAX_CFGLEN`, `enum mm_keytype`, prototypes for auth/key/PAM/GSS/state/mux glue helpers.
- **Dependencies:** Consumed across sshd/auth/session codepaths.
- **Integration role:** Stable interface for privsep RPC clients.
- **Risks:** Message-size limits are security/perf critical; changing them affects protocol assumptions.
- **Study notes:** Track callers that may approach `MONITOR_MAX_CFGLEN` (large configs/includes).

### `sources/base-system/openssh-portable/msg.c`
- **Purpose:** Generic framed message send/recv helpers (`len + type + payload`) for local IPC.
- **Important symbols/configuration:** `ssh_msg_send()`, `ssh_msg_recv()`.
- **Dependencies:** `sshbuf`, `atomicio`, byte-order helpers from `misc.h`.
- **Integration role:** Lightweight transport utility reused outside monitor-specific code.
- **Risks:** Relies on trusted `sshbuf_max_size`; no retry around partial framing failures beyond atomicio.
- **Study notes:** Compare framing with monitor RPC framing; similar but separate utility.

### `sources/base-system/openssh-portable/msg.h`
- **Purpose:** Public prototypes for `msg.c`.
- **Important symbols/configuration:** `ssh_msg_send`, `ssh_msg_recv`.
- **Dependencies:** `sshbuf` forward declaration.
- **Integration role:** Interface layer.
- **Risks:** Minimal.
- **Study notes:** No protocol constants here; only transport primitives.

### `sources/base-system/openssh-portable/mux.c`
- **Purpose:** SSH connection multiplexing master/client implementation over a UNIX control socket (`ControlMaster`/`ControlPath`).
- **Important symbols/configuration:** MUX protocol message constants (`MUX_C_*`, `MUX_S_*`), handler table `mux_master_handlers`, session/stdio forward confirm callbacks, `muxserver_listen()`, `muxclient()`, extension flag `MUX_EXT_INFO`.
- **Dependencies:** Channels, clientloop, forwarding, fd passing (`monitor_fdpass`), terminal/raw mode, config `Options`.
- **Integration role:** Lets one SSH TCP connection host multiple logical sessions/forwards; handles control commands (open, forward, terminate, info, proxy).
- **Risks:** Complex state linking between control/session channels (`ctl_chan`, `ctl_child_id`); fd-passing failures; race/error handling around control socket setup and pause/resume (`mux_pause`); permission prompts affect flow.
- **Study notes:** Follow master read callback dispatch path and client request/reply sequencing (`muxclient_request_id`); inspect remote forward delayed reply via global confirm callback.

### `sources/base-system/openssh-portable/myproposal.h`
- **Purpose:** Central default algorithm proposal strings for KEX, hostkey algorithms, ciphers, MACs, compression, CA sig algs.
- **Important symbols/configuration:** `KEX_SERVER_KEX`, `KEX_CLIENT_KEX`, `KEX_DEFAULT_PK_ALG`, `SSH_ALLOWED_CA_SIGALGS`, `KEX_SERVER/CLIENT`.
- **Dependencies:** Consumed by KEX negotiation code and server/client defaults.
- **Integration role:** Baseline crypto policy and algorithm preference ordering.
- **Risks:** Ordering directly impacts interoperability and cryptographic posture; changes can break old peers or weaken defaults.
- **Study notes:** Note post-quantum hybrids (`mlkem768x25519`, `sntrup761x25519`) prioritized first.

### `sources/base-system/openssh-portable/nchan.c`
- **Purpose:** Channel close/state machine logic for SSH2 “new channel” protocol behavior.
- **Important symbols/configuration:** input/output states (`CHAN_INPUT_*`, `CHAN_OUTPUT_*`), transitions (`chan_read_failed`, `chan_ibuf_empty`, `chan_rcvd_ieof`, `chan_rcvd_oclose`, `chan_write_failed`, `chan_is_dead`), packet emitters (`chan_send_eof2`, `chan_send_close2`, `chan_send_eow2`).
- **Dependencies:** `channels.h`, packet send API, compat flags (`SSH_NEW_OPENSSH`, `SSH_BUG_EXTEOF`).
- **Integration role:** Governs correctness of channel teardown, EOF/EOW/CLOSE semantics, and safe fd shutdown.
- **Risks:** State transition bugs can cause hangs, data loss, or premature close; compat-path conditions are subtle.
- **Study notes:** Map transition functions to diagrams in `nchan2.ms`; pay attention to distinctions between local vs remote channels and larval channels.

### `sources/base-system/openssh-portable/nchan.ms`
- **Purpose:** Historical design doc/diagram for protocol 1.5 channel close handshake.
- **Important symbols/configuration:** INPUT/OUTPUT state diagrams with IEOF/OCLOSE semantics.
- **Dependencies:** Documentation only.
- **Integration role:** Background for legacy behavior and design rationale.
- **Risks:** Can diverge from current code over time.
- **Study notes:** Useful for conceptual history; current implementation focus is SSH2 path.

### `sources/base-system/openssh-portable/nchan2.ms`
- **Purpose:** Design doc/diagram for SSH2 channel close protocol behavior.
- **Important symbols/configuration:** Simplified EOF/CLOSE-driven input/output state diagrams.
- **Dependencies:** Documentation only.
- **Integration role:** Closest textual model for `nchan.c` SSH2 teardown logic.
- **Risks:** Might not reflect all compat quirks present in code.
- **Study notes:** Cross-check diagram transitions against `chan_rcvd_ieof`, `chan_rcvd_oclose`, `chan_is_dead`.

### `sources/base-system/openssh-portable/openssh.xml.in`
- **Purpose:** Solaris SMF service manifest template for OpenSSH server.
- **Important symbols/configuration:** service name placeholder `__SYSVINIT_NAME__`, disabled-by-default instance, dependencies (`filesystem/local`, `milestone/network`), start/stop methods.
- **Dependencies:** Solaris SMF framework and substituted build-time paths.
- **Integration role:** Packaging/runtime service management artifact, not core SSH logic.
- **Risks:** Incorrect substitutions or dependency names break service startup integration.
- **Study notes:** Verify generated manifest values during packaging, especially method paths and manpage section.

### `sources/base-system/openssh-portable/opensshd.init.in`
- **Purpose:** SysV-style init script template to start/stop/restart `sshd`.
- **Important symbols/configuration:** `SSHD`, `PIDFILE` detection via `sshd_config` `PidFile`, `ssh-keygen -A` pre-start, shell placeholders (`@...@`).
- **Dependencies:** target shell, coreutils (`grep`, `awk`, `tr`), installed ssh binaries.
- **Integration role:** Legacy service control for non-SMF/non-systemd environments.
- **Risks:** PID parsing is fragile; no robust “already running” detection; script assumes readable PID file and simple config formatting.
- **Study notes:** Treat as distro packaging artifact; modern systems may supersede with native service units.

