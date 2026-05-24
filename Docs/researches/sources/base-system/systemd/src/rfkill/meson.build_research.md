# Research: sources/base-system/systemd/src/rfkill/meson.build

Source group: `group-008798-2194db0df738`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/rfkill/meson.build`

- **Purpose**: Registers the `systemd-rfkill` executable in systemd’s build graph.
- **Important symbols/configuration**:
  - `executables += [...]`: appends one libexec target.
  - `name: 'systemd-rfkill'`: binary name.
  - `conditions: ['ENABLE_RFKILL']`: compile/install only when rfkill support is enabled.
  - `sources: files('rfkill.c')`: single translation unit.
- **Dependencies**: Relies on Meson-side variables/macros (`executables`, `libexec_template`, `ENABLE_RFKILL`) defined elsewhere in systemd’s build system.
- **Integration role**: Build-time gate for including rfkill state persistence service binary; no runtime logic here.
- **Risks**:
  - If `ENABLE_RFKILL` is disabled or misconfigured, runtime rfkill state restore/save behavior is absent.
  - Implicit dependency on shared Meson templates; breakage if template schema changes.
- **Study notes**:
  - Cross-check where `ENABLE_RFKILL` is set and how this binary is wired to unit activation.
  - Trace `libexec_template` defaults (install dir, hardening flags, etc.) for operational behavior.

## `sources/base-system/systemd/src/rfkill/rfkill.c`

- **Purpose**: Implements `systemd-rfkill`, which restores rfkill soft-block state on device add and persists updated state to `/var/lib/systemd/rfkill/`.
- **Important symbols/configuration**:
  - `EXIT_USEC` (`5s`): idle timeout before process exits after draining events.
  - `write_queue_item` + `Context`: deferred state-write queue and rfkill fd lifecycle.
  - `rfkill_type_table` + `rfkill_type_to_string()`: maps kernel rfkill type IDs to stable names for file naming/logging.
  - `determine_state_file()`: builds state path using `ID_PATH:type` when available, else type-only fallback.
  - `load_state()`: on `RFKILL_OP_ADD`, reads saved value and writes `RFKILL_OP_CHANGE` back to `/dev/rfkill`; if missing/truncated file, seeds it from current event state.
  - `save_state_queue()` / `save_state_cancel()`: coalesces pending writes by idx/path; handles device removal.
  - `context_save_and_clear()`: flushes queued writes atomically at process teardown.
  - `run()`: main event loop; reads `/dev/rfkill`, handles `ADD/DEL/CHANGE`, sends `READY=1` via `sd_notify` once initial backlog is drained.
- **Dependencies**:
  - Kernel/userspace ABI: `<linux/rfkill.h>`, `/dev/rfkill`, `struct rfkill_event`, `RFKILL_EVENT_SIZE_V1`.
  - systemd libs/helpers: `sd-daemon`, `sd-device`, fd/file/log helpers, device init wait, reboot-state policy (`shall_restore_state()`).
  - Filesystem persistence: `/var/lib/systemd/rfkill/*`, atomic write helpers.
- **Integration role**:
  - Bridges kernel rfkill event stream and persistent policy state.
  - Cooperates with socket/fd-passing (`sd_listen_fds`) for service manager integration.
  - Uses udev properties (`ID_PATH`) to disambiguate per-device state where possible.
- **Risks**:
  - Deferred-write design means last changes can be lost if process is killed before normal cleanup.
  - Explicit note: indices that disappear after change may never be persisted.
  - Fallback filename by `type` (without `ID_PATH`) can cause collisions between multiple devices of same type.
  - Unknown rfkill types are ignored; future kernel types need table updates to persist.
  - Partial read/write safeguards exist, but behavior depends on kernel ABI compatibility and event size guarantees.
- **Study notes**:
  - Verify when/where `shall_restore_state()` is true to understand restore policy boundaries.
  - Inspect associated unit files/socket activation to confirm lifecycle and when queue flush typically occurs.
  - Review `device_wait_for_initialization()` and `ID_PATH` reliability across hotplug timing scenarios.
  - Examine shutdown/restart paths to quantify persistence window and potential data loss edge cases.

