# Research: sources/virtualization-containers/qemu/chardev/chardev-internal.h

Source group: `group-036100-bd2a34b8d74a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/chardev/baum.c`
- **Purpose:** Implements a Baum braille display chardev backend (`chardev-braille`) using BrlAPI, translating guest Baum protocol packets to host braille output and host key events back to guest packets.
- **Important symbols/config:** `BaumChardev`; packet constants (`BAUM_REQ_*`, `BAUM_RSP_*`); `nabcc_translation` table (`DOTS2ASCII`/`ASCII2DOTS`); bounded geometry (`X_MAX=84`, `Y_MAX=1`); deferred init via `baum_deferred_init`; buffering (`in_buf`, `out_buf`) and timeout (`cellCount_timer`).
- **Dependencies:** QEMU chardev core + frontend APIs, QEMU timer/main-loop, console APIs, BrlAPI (`brlapi__openConnection`, `brlapi__write`, `brlapi__readKey`), QOM module registration.
- **Integration role:** Optional module (enabled in `meson.build` when `brlapi.found()`), appears as `-chardev braille,...`; bridges serial-style guest protocol with accessibility stack on host.
- **Risks:** Manual packet framing/escape handling is fragile; output ring-buffer may drop pending data when overflowed; key mapping coverage is selective; Windows note indicates fd/pointer mismatch is tolerated but non-ideal.
- **Study notes:** Trace `baum_eat_packet()` and `baum_chr_read()` first; these are the protocol core in each direction.

## FILE: `sources/virtualization-containers/qemu/chardev/char-console.c`
- **Purpose:** Windows console chardev (`TYPE_CHARDEV_CONSOLE`) that binds to `STD_OUTPUT_HANDLE`.
- **Important symbols/config:** `console_chr_open()` uses `win_chr_set_file(..., keep_open=true)` then emits `CHR_EVENT_OPENED`.
- **Dependencies:** `char-win.h` (Windows chardev base), QOM type system.
- **Integration role:** Backend for legacy `con:` compatibility path parsed in `char.c`.
- **Risks:** Output-only behavior in this file; input path depends on broader win chardev stack.
- **Study notes:** Tiny adapter class over `TYPE_CHARDEV_WIN`.

## FILE: `sources/virtualization-containers/qemu/chardev/char-fd.c`
- **Purpose:** Abstract FD-based chardev base (`TYPE_CHARDEV_FD`) for Unix-like backends.
- **Important symbols/config:** `FDChardev` usage; `fd_chr_write()`, `fd_chr_read_poll()`, `fd_chr_read()`; `qemu_chr_open_fd()` handles shared or split in/out FDs; custom `FDSource` merges child conditions.
- **Dependencies:** QIO file channels, GLib sources, `char-io.c` watch helpers.
- **Integration role:** Parent class for `file`, `pipe`, `serial`, `stdio` (non-Windows), etc.
- **Risks:** Nonblocking behavior/error mapping is backend-sensitive; EOF immediately triggers close event; event aggregation logic is subtle.
- **Study notes:** Understand `qemu_chr_open_fd()` and `fd_chr_update_read_handler()` to reason about most Unix backends.

## FILE: `sources/virtualization-containers/qemu/chardev/char-fe.c`
- **Purpose:** Frontend-side API layer (`qemu_chr_fe_*`) for devices using chardev backends.
- **Important symbols/config:** write/read wrappers, handler registration (`qemu_chr_fe_set_handlers_full`), lifecycle (`init/deinit`), mux focus (`qemu_chr_fe_take_focus`), msgfd helpers, replay-aware read/write paths.
- **Dependencies:** `char-io`, `chardev-internal` mux helpers, replay subsystem.
- **Integration role:** Core contract between backend chardev objects and all frontend consumers (serial devices, monitor, etc.).
- **Risks:** `qemu_chr_fe_printf()` is explicitly blocking; `qemu_chr_fe_get_driver()` marked unsafe for hotswap users; handler misconfiguration can silently disable reads.
- **Study notes:** This file defines operational semantics for “open”, “connected”, and event propagation on FE side.

## FILE: `sources/virtualization-containers/qemu/chardev/char-file.c`
- **Purpose:** File-backed chardev (`TYPE_CHARDEV_FILE`) with optional separate input file on non-Windows.
- **Important symbols/config:** parse options `path`, `input-path`, `append`; open flags differ by platform; emits `CHR_EVENT_OPENED`.
- **Dependencies:** On Unix uses `char-fd` helpers; on Windows uses `char-win`.
- **Integration role:** Simple logging/pipe-to-file endpoint backend.
- **Risks:** Windows does not support `input-path`; error handling must close partially-opened fds/handles correctly.
- **Study notes:** Good reference for parse/open split pattern in backend implementations.

## FILE: `sources/virtualization-containers/qemu/chardev/char-hmp-cmds.c`
- **Purpose:** HMP command wrappers for chardev operations.
- **Important symbols/config:** `hmp_info_chardev`, `hmp_chardev_add/change/remove/send_break`, `hmp_ringbuf_read/write`, completion helpers.
- **Dependencies:** QMP char commands (`qapi-commands-char.h`), monitor/HMP infrastructure, QemuOpts parsing.
- **Integration role:** Human monitor UX layer over QMP chardev control plane.
- **Risks:** Argument parsing errors are common failure path; ringbuf read output escapes control chars but is text-centric.
- **Study notes:** Useful map of management operations exposed to users/admin scripts.

## FILE: `sources/virtualization-containers/qemu/chardev/char-hub.c`
- **Purpose:** Hub chardev (`TYPE_CHARDEV_HUB`) fan-in/fan-out aggregator: many backends ↔ one frontend.
- **Important symbols/config:** `HubChardev`, `HubCharBackend`, `MAX_HUB`; `hub_chr_write()` tracks per-backend progress via `be_written`/`be_min_written`; backend attach from `chardevs.N` list.
- **Dependencies:** frontend APIs, `chardev-internal.h`.
- **Integration role:** Composite routing device; unlike mux, aggregates multiple backend endpoints.
- **Risks:** Partial-write bookkeeping is complex; no backend detach path; EAGAIN handling depends on remembered backend index.
- **Study notes:** Compare with mux to understand complementary composition patterns (hub vs frontend multiplexing).

## FILE: `sources/virtualization-containers/qemu/chardev/char-io.c`
- **Purpose:** Shared I/O utilities for chardev watch registration and channel send helpers.
- **Important symbols/config:** `io_add_watch_poll()` dynamic watch gating via `fd_can_read`; `remove_fd_in_watch()`; `io_channel_send_full()` supports optional fd-passing and EAGAIN semantics.
- **Dependencies:** QIO channels, GLib `GSource`.
- **Integration role:** Common event-loop glue used by fd/socket/pty/udp backends.
- **Risks:** Design intentionally avoids child-source prepare interactions; wrong usage can starve or over-read FE.
- **Study notes:** Central for understanding backpressure behavior.

## FILE: `sources/virtualization-containers/qemu/chardev/char-mux.c`
- **Purpose:** Multiplexer chardev (`TYPE_CHARDEV_MUX`) sharing one backend across up to `MAX_MUX` frontends with focus switching and escape-command handling.
- **Important symbols/config:** global `term_escape_char`; `mux_proc_byte()` command set (`h/x/s/t/b/c/%`); per-frontend ring buffers (`MUX_BUFFER_SIZE`); deferred open flow via `suspend_mux_open()` / `resume_mux_open()`.
- **Dependencies:** block backend commit (`blk_commit_all`), QMP quit, bitops, FE API.
- **Integration role:** Powers monitor/console sharing scenarios and `mux=on`.
- **Risks:** Command parsing in data stream can surprise users; blocking write comments remain (`qemu_chr_write_all` paths); focus/event ordering subtle.
- **Study notes:** Track interaction with `qemu_chr_fe_init()` path in `char-fe.c`.

## FILE: `sources/virtualization-containers/qemu/chardev/char-null.c`
- **Purpose:** Null sink chardev backend.
- **Important symbols/config:** `null_chr_open()` returns true; inherits default write behavior from base class.
- **Dependencies:** minimal (`char.h`, module/QOM).
- **Integration role:** no-op endpoint for disabling output paths cleanly.
- **Risks:** Silent data discard by design.
- **Study notes:** Baseline backend for testing parser/type plumbing.

## FILE: `sources/virtualization-containers/qemu/chardev/char-parallel.c`
- **Purpose:** Host parallel-port chardev (`TYPE_CHARDEV_PARALLEL`) with ioctl bridge for guest-side parallel operations.
- **Important symbols/config:** OS-specific `parallel_chr_ioctl`; Linux mode switching via `pp_hw_mode` + `PPSETMODE`; open via `path`; finalize releases claimed port.
- **Dependencies:** platform ioctl headers (`ppdev`, BSD ppi), `char-fd` open helper.
- **Integration role:** Maps guest parallel device control to host parallel hardware.
- **Risks:** Highly platform-dependent behavior; many ioctl failures map to `-ENOTSUP`; Linux EPP read/write expects full byte counts else `-EIO`.
- **Study notes:** Guarded by `HAVE_CHARDEV_PARALLEL`; may be absent in many builds.

## FILE: `sources/virtualization-containers/qemu/chardev/char-pipe.c`
- **Purpose:** Named-pipe/FIFO chardev backend.
- **Important symbols/config:** Unix tries `<path>.in` and `<path>.out`, falls back to single path; Windows creates named pipe and waits for connection.
- **Dependencies:** Unix `char-fd`; Windows `char-win`.
- **Integration role:** IPC bridge to external processes via pipe endpoints.
- **Risks:** Blocking/connection semantics differ sharply by platform; fallback path behavior can mask misconfiguration.
- **Study notes:** Good example of dual-fd vs single-fd backend setup.

## FILE: `sources/virtualization-containers/qemu/chardev/char-pty.c`
- **Purpose:** PTY backend (`TYPE_CHARDEV_PTY`) that allocates a host pseudo-terminal and exposes its path.
- **Important symbols/config:** `PtyChardev` state (`connected`, timer, `pty_name`, optional symlink `path`); reconnection polling via timer; raw PTY setup (`qemu_openpty_raw`).
- **Dependencies:** termios/openpty variants, `char-io` watch helpers, QIO file channel.
- **Integration role:** Common interactive host terminal integration (`char device redirected to ...`).
- **Risks:** Connection-state transitions are race-sensitive; symlink creation failure aborts open; writes while disconnected are treated as consumed (`return len`).
- **Study notes:** `pty_chr_state()` is key for open/close events and watch lifecycle.

## FILE: `sources/virtualization-containers/qemu/chardev/char-ringbuf.c`
- **Purpose:** In-memory circular buffer backend (`TYPE_CHARDEV_RINGBUF`, alias `TYPE_CHARDEV_MEMORY`) with QMP read/write APIs.
- **Important symbols/config:** power-of-two `size` requirement; overwrite-oldest policy when full; `qmp_ringbuf_write/read` support base64 format.
- **Dependencies:** QMP char API, base64 helpers, QOM.
- **Integration role:** Debug/log capture backend and monitor-readable buffer.
- **Risks:** Text mode read has explicit UTF-8 FIXME; oldest data loss on overflow is intentional.
- **Study notes:** Thread safety: read path takes `chr_write_lock`; write path itself does not lock here because caller typically holds lock.

## FILE: `sources/virtualization-containers/qemu/chardev/char-serial.c`
- **Purpose:** Host serial/TTY backend (`TYPE_CHARDEV_SERIAL`) with parameter and modem-line ioctl support.
- **Important symbols/config:** POSIX `tty_serial_init`; ioctl commands (`SET_PARAMS`, `SET_BREAK`, `GET/SET_TIOCM`); Windows path uses `win_chr_serial_init`.
- **Dependencies:** Unix termios/ioctl + `char-fd`; Windows `char-win`.
- **Integration role:** Direct host serial device bridge for guest serial ports.
- **Risks:** Speed mapping is heuristic (`speed * 10 / 11`, nearest supported baud); platform ioctl support may vary.
- **Study notes:** Look at `serial_chr_ioctl()` for guest-visible control-line behavior.

## FILE: `sources/virtualization-containers/qemu/chardev/char-socket.c`
- **Purpose:** Socket chardev backend supporting TCP/Unix/fd/vsock, server/client modes, reconnect, telnet/tn3270/websocket, TLS, fd passing, yank integration.
- **Important symbols/config:** `SocketChardev` state machine (`DISCONNECTED/CONNECTING/CONNECTED`); async connect tasks; reconnect timer; telnet IAC parsing/negotiation; TLS/websocket handshakes; QMP option validation.
- **Dependencies:** QIO socket/websock/tls/listener/task, yank framework, socket QAPI types, `char-io`.
- **Integration role:** Most feature-rich network-facing chardev; used for remote consoles, monitor, and IPC.
- **Risks:** Large state surface area; handshake layering and reconnect paths are complex; fd-pass lifecycle requires strict cleanup; possible data/event ordering hazards handled via watch priorities.
- **Study notes:** Start with `tcp_chr_open()`, then trace `tcp_chr_new_client()` and `update_ioc_handlers()`.

## FILE: `sources/virtualization-containers/qemu/chardev/char-stdio.c`
- **Purpose:** Stdio backend (`TYPE_CHARDEV_STDIO`) with terminal mode management on non-Windows.
- **Important symbols/config:** single-use global guard `stdio_in_use`; `signal` option toggles ISIG handling; echo control via `stdio_chr_set_echo`; SIGCONT handler restores terminal state.
- **Dependencies:** Unix termios/fcntl + `char-fd`; Windows uses alternate class parent.
- **Integration role:** Default interactive console path; used heavily by `-nographic`/CLI workflows.
- **Risks:** Global static state means multiple stdio chardevs are forbidden; terminal restoration depends on cleanup/atexit paths.
- **Study notes:** Compatibility behavior (`signal=off` for muxed stdio monitor) is configured in `char.c`, not here.

## FILE: `sources/virtualization-containers/qemu/chardev/char-udp.c`
- **Purpose:** UDP datagram chardev backend (`TYPE_CHARDEV_UDP`).
- **Important symbols/config:** parse remote `host/port`, optional local bind `localaddr/localport`; buffered receive (`bufcnt/bufptr`) flushed by FE write capacity.
- **Dependencies:** QIO socket datagram APIs, `char-io` polling helper.
- **Integration role:** Simple packet-oriented transport for char streams.
- **Risks:** No session semantics; read handler removes watch on read failure; naming typo `upd_chr_open` is harmless but easy to miss.
- **Study notes:** `udp_chr_flush_buffer()` shows how backpressure is handled across datagram reads.

## FILE: `sources/virtualization-containers/qemu/chardev/char-win-stdio.c`
- **Purpose:** Windows stdio backend base (`TYPE_CHARDEV_WIN_STDIO`) handling console/non-console input models.
- **Important symbols/config:** wait-object callbacks (`win_stdio_wait_func`, `win_stdio_thread_wait_func`), background thread for non-console stdin, echo toggling.
- **Dependencies:** Windows handles/events/threads, QEMU main-loop wait-object APIs.
- **Integration role:** Parent for Windows stdio chardev variants.
- **Risks:** Uses `TerminateThread` in finalize (forceful termination risk); multiple handle lifecycle branches increase leak/error complexity.
- **Study notes:** Separate input path for console vs redirected stdin is critical behavior difference.

## FILE: `sources/virtualization-containers/qemu/chardev/char-win.c`
- **Purpose:** Windows generic chardev base (`TYPE_CHARDEV_WIN`) for serial/pipe-like HANDLE-backed I/O.
- **Important symbols/config:** overlapped read/write (`win_chr_read`, `win_chr_write`); poll callbacks for serial (`win_chr_serial_poll`) and named pipes (`win_chr_pipe_poll`); `win_chr_set_file`.
- **Dependencies:** Windows COM/pipe APIs, main-loop polling hooks.
- **Integration role:** Common implementation reused by `char-console`, `char-file`(win), `char-pipe`(win), `char-serial`(win).
- **Risks:** Mixed synchronous/overlapped paths and polling callbacks require careful teardown ordering.
- **Study notes:** Finalizer decides which polling callback to remove based on `fpipe`.

## FILE: `sources/virtualization-containers/qemu/chardev/char.c`
- **Purpose:** Core chardev framework: type base class, backend registration/open, compat parsing, QMP management APIs, logging, replay integration, lifecycle.
- **Important symbols/config:** `qemu_chr_write` + lock/replay semantics; FE callbacks (`qemu_chr_be_write/event`); `qemu_chr_parse_compat`; options schema `qemu_chardev_opts`; hotswap (`qmp_chardev_change`); container root `get_chardevs_root()`.
- **Dependencies:** QOM, QAPI char commands, replay, monitor helpers, yank, options/config system.
- **Integration role:** Central dispatcher and policy layer all backend files plug into.
- **Risks:** Very broad responsibility; compat parser has many legacy branches; hotswap and yank handover paths are complex and easy to regress.
- **Study notes:** Read in this order: parse (`qemu_chr_parse_opts`) → create (`qemu_chardev_new`) → runtime I/O (`qemu_chr_write`/`qemu_chr_be_*`) → management (`qmp_*`).

## FILE: `sources/virtualization-containers/qemu/chardev/chardev-internal.h`
- **Purpose:** Internal shared definitions for mux/hub implementations.
- **Important symbols/config:** limits `MAX_HUB=4`, `MAX_MUX=4`, `MUX_BUFFER_SIZE=32`; `MuxChardev`, `HubChardev`, `HubCharBackend`; helper declarations (`mux_set_focus`, attach/detach).
- **Dependencies:** `char.h`, `char-fe.h`, QOM macros.
- **Integration role:** Private contract consumed by `char-mux.c`, `char-hub.c`, and parts of FE/core.
- **Risks:** Hard-coded caps affect scalability/features; comments note hub backend detach is unsupported.
- **Study notes:** Defines key invariants used by mux/hub write/event logic.

## FILE: `sources/virtualization-containers/qemu/chardev/meson.build`
- **Purpose:** Build wiring for chardev sources and optional modules.
- **Important symbols/config:** platform split (`windows` vs non-Windows file sets); always-built core list; optional modules map `chardev_modules` (`baum` gated by `brlapi`, `spice` gated by `spice`).
- **Dependencies:** Meson source sets (`chardev_ss`, `module_ss`, `system_ss`), external deps (`brlapi`, `pixman`, `spice`).
- **Integration role:** Determines which backends are compiled in vs loadable modules.
- **Risks:** Feature availability is build-time dependent; runtime expectations must match compiled module set.
- **Study notes:** Explains why `baum.c` is modular while most backends are built into chardev/system sets.

## FILE: `sources/virtualization-containers/qemu/chardev/msmouse.c`
- **Purpose:** Emulates a Microsoft-compatible serial mouse chardev (`chardev-msmouse`) and injects host input events.
- **Important symbols/config:** movement/button encoding macros (`MSMOUSE_*`), FIFO output queue (`MSMOUSE_BUF_SZ`), serial PnP/ID payload (`mouse_id`, `pnp_data`), power gating via modem control (`RTS|DTR`).
- **Dependencies:** input subsystem (`qemu_input_handler_register`), FIFO utility, serial ioctl constants.
- **Integration role:** Virtual serial peripheral endpoint; doesn’t send normal `CHR_EVENT_OPENED`, acts as device-like chardev.
- **Risks:** Queue overflow drops events; behavior depends on host input sync timing; modem line state directly controls output/reset behavior.
- **Study notes:** `msmouse_chr_ioctl()` is the key for power/reset and PnP handshake behavior.

