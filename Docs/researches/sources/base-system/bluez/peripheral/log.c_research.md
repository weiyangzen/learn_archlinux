# sources/base-system/bluez/peripheral/log.c

- Purpose: Minimal kernel log endpoint lifecycle (`/dev/kmsg`) for peripheral process startup/shutdown.
- Important symbols/config:
  - Global `kmsg_fd` state.
  - `log_open()` opens `/dev/kmsg` with `O_WRONLY | O_NOCTTY | O_CLOEXEC`.
  - `log_close()` closes/reset FD.
- Dependencies:
  - POSIX fd APIs plus kernel `kmsg` device availability.
- Integration role:
  - Invoked by `main.c` around GAP runtime; currently acts as capability setup rather than active logger.
- Risks:
  - No write API in this module, so opened fd is unused by this code path.
  - On systems without `kmsg` access permissions, only stderr message is emitted.
- Study notes:
  - Looks prepared for future integration where BlueZ shared logging might redirect to this fd.
