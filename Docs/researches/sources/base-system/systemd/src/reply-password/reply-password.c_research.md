# Research: sources/base-system/systemd/src/reply-password/reply-password.c

Source group: `group-008786-fb7933eec73e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/reply-password/meson.build`
- **Purpose:** Registers a small libexec binary named `systemd-reply-password`.
- **Important symbols/configuration:**
  - Appends to `executables`.
  - Uses `libexec_template + { 'name': 'systemd-reply-password', 'sources': files('reply-password.c') }`.
- **Dependencies/build role:**
  - Relies on Meson-side `libexec_template` conventions (install path, default flags, etc., defined elsewhere).
  - Single-source target: `reply-password.c`.
- **Integration role:**
  - Makes this helper available as an internal executable in the broader systemd build.
- **Risks/notes:**
  - Behavior/packaging is strongly coupled to how `libexec_template` is defined in parent Meson files.

## FILE: `sources/base-system/systemd/src/reply-password/reply-password.c`
- **Purpose:** CLI helper that sends a password reply (or cancel signal) over a UNIX datagram socket.
- **Important symbols/configuration:**
  - `send_on_socket(int fd, const char *socket_name, const void *packet, size_t size)`:
    - Validates UNIX socket path via `sockaddr_un_set_path`.
    - Sends with `sendto(..., MSG_NOSIGNAL, ...)`.
  - `run(int argc, char *argv[])`:
    - Requires exactly 2 args after program name: mode and socket path.
    - Mode `"1"`: reads one line from `stdin`, builds packet `"+" + line`, sends `1 + strlen(line) + 1` bytes.
    - Mode `"0"`: sends `"-"` with length `1`.
    - Creates `AF_UNIX`/`SOCK_DGRAM` socket with `SOCK_CLOEXEC|SOCK_NONBLOCK`.
  - `DEFINE_MAIN_FUNCTION(run)` wires entrypoint.
- **Dependencies:**
  - Internal systemd helpers: `fd-util.h`, `fileio.h`, `log.h`, `main-func.h`, `socket-util.h`, `string-util.h`.
  - libc/syscalls: `socket()`, `sendto()`, AF_UNIX addressing.
- **Integration role:**
  - Acts as a protocol adapter from stdin/user input to a local UNIX socket consumer (password request/reply flow).
- **Risks:**
  - Nonblocking datagram send is one-shot; transient send failures (e.g., queue full) are not retried.
  - Socket destination comes from argv; correctness/trust depends on caller.
  - Protocol framing is minimal (`"+"`/`"-"`); strict receiver expectations are required.
- **Study notes:**
  - Secret-handling intent is visible via `_cleanup_(erase_and_freep)` for sensitive buffers.
  - Confirm `read_line()` newline behavior in `fileio` to understand exact wire payload format.

