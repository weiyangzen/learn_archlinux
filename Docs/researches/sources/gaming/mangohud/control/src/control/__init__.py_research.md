# Research: sources/gaming/mangohud/control/src/control/__init__.py

Source group: `group-017893-73949528df94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/control/src/control/__init__.py`

### Purpose
CLI control client for MangoHud’s Unix-domain control socket. It connects to the MangoHud server, parses initial metadata messages, optionally prints socket/device/protocol info, and sends runtime control commands (HUD toggle, logging control, FCAT toggle).

### Important Symbols / Configuration
- `TIMEOUT = 1.0`: default parser receive timeout.
- Protocol keys:
  - `VERSION_HEADER = b"MangoHudControlVersion"`
  - `DEVICE_NAME_HEADER = b"DeviceName"`
  - `MANGOHUD_VERSION_HEADER = b"MangoHudVersion"`
- `DEFAULT_SERVER_ADDRESS = "\0mangohud"`: abstract Unix socket name (Linux abstract namespace).
- `Connection`:
  - Creates `AF_UNIX/SOCK_STREAM` socket.
  - Registers fd with `epoll` using `EPOLLIN | EPOLLPRI | EPOLLERR`.
  - `recv(timeout)` contract:
    - `None` on error/disconnect
    - `b""` on timeout
    - payload bytes on success
- `MsgParser`:
  - Parses framed protocol `:cmd=param;` using byte-level state machine.
  - `readCmd(ncmds, timeout)` accumulates up to `ncmds` parsed `(cmd, param)` tuples.
- CLI commands (`argparse` subparsers):
  - `toggle-hud`, `toggle-logging`, `start-logging`, `stop-logging`, `toggle-fcat`
  - `--info`, `--socket/-s`

### Dependencies
- Standard library only: `socket`, `select` (epoll), `time`, `argparse`, `sys`, `os` (imported but unused), `collections.namedtuple` (imported but unused).
- Platform dependency: epoll + abstract Unix sockets imply Linux-specific behavior.

### Integration Role
- Serves as a thin user-facing control surface for MangoHud runtime features.
- Expects MangoHud server protocol framing and startup metadata; sends command strings matching server command names (`logging`, `hud`, `fcat`).
- Socket name override via `--socket` supports non-default control endpoints.

### Risks / Edge Cases
- `control()` does not guard `msgs = msgparser.readCmd(3)` against `None`; disconnection before iteration would raise (`for m in msgs` on `None`).
- `MsgParser` fixed 4096-byte buffers for cmd/param without bounds checks; oversized tokens can overflow index usage.
- Parser discards partial message state when buffer ends (`self.buffer = None`), which may drop fragmented frames across recv boundaries.
- `stop-logging` response check uses `str(conn.recv(3))` substring matching; brittle if framing/encoding differs.
- Connection failure exits process directly (`sys.exit(1)`), limiting reusability as library code.

### Study Notes
- Protocol framing is simple and textual; easiest path to extend is adding new `args.cmd` branch with `conn.send(b":newcmd;")` style payload.
- Handshake reads exactly 3 messages and maps by header, so server-side ordering is not required but presence is assumed.
- If researching reliability improvements, prioritize:
  1. Defensive handling for `readCmd` returning `None`
  2. Streaming parser continuity across partial recv chunks
  3. Buffer bounds checks and explicit protocol error handling

