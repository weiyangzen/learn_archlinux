# Research: sources/desktop/xdg-desktop-portal-gnome/demo/display-config-mock.py

Source group: `group-017658-99552962485d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/demo/README.md`
- **Purpose**: Entry-point instructions for running demo workflows against local `xdg-desktop-portal-gnome` changes.
- **Important commands/config**:
  - `./build-and-run.sh ashpd-demo`: builds local tree, runs demo app, temporarily overrides user systemd unit.
  - `./mock-build-and-run.sh ashpd-demo`: same flow plus mocked display config service for monitor-selection UI scenarios.
  - `./follow-xdpg-log.sh`: tails service logs.
- **Dependencies**: `ashpd-demo` external project, systemd user services, scripts in same folder.
- **Integration role**: Connects developer workflow (build + runtime override + UI exercise + log inspection).
- **Risks**: Implies temporary service override behavior; if cleanup fails, user may keep running local binary unintentionally.
- **Study notes**: Cross-check cleanup behavior in `build-and-run.sh` trap and mock override reversal in `mock-build-and-run.sh`.

## `sources/desktop/xdg-desktop-portal-gnome/demo/build-and-run.sh`
- **Purpose**: Build local project and run arbitrary command (`$@`) while routing user service `xdg-desktop-portal-gnome` to locally built binary.
- **Important symbols/config**:
  - `ROOT_DIR`, `BUILD_DIR`.
  - `UNIT_OVERRIDE_FILE=$HOME/.config/systemd/user/xdg-desktop-portal-gnome.service.d/override.conf`.
  - `clear_override()` removes override, reloads daemon, restarts service.
  - `trap clear_override EXIT` only set when script creates override itself.
  - Override `ExecStart` points to `"$BUILD_DIR/src/xdg-desktop-portal-gnome" --verbose`.
- **Dependencies**: `realpath`, `meson`, `ninja`, `systemctl --user`, writable user config dir.
- **Integration role**: Core orchestration used by README and mock wrapper; ensures demo app sees local portal behavior.
- **Risks**:
  - If override pre-exists, trap is not installed; script won’t clean that override.
  - `rmdir $(dirname "$UNIT_OVERRIDE_FILE")` may fail noisily in edge cases (suppressed via `|| true` only on `rmdir`, not `rm`).
  - Uses unquoted command substitution in a few places (`$(dirname ...)`) with low but real path-safety risk.
- **Study notes**: Verify behavior on abnormal termination and whether service restart race impacts demo startup timing.

## `sources/desktop/xdg-desktop-portal-gnome/demo/display-config-mock.py`
- **Purpose**: Provide a mock D-Bus implementation of Mutter display config to exercise monitor-selection behavior under varied layouts.
- **Important symbols/config**:
  - D-Bus path/interface/name:
    - `OPATH=/org/gnome/Mutter/DisplayConfig`
    - `IFACE=org.gnome.Mutter.DisplayConfig`
    - `BUS_NAME=org.gnome.Mutter.DisplayConfigMock`
  - `DISPLAY_CONFIGS`: rotating list of synthetic monitor topologies (single, mixed-scale multi-monitor, grids, long vertical stacks).
  - `display_mock(...)`: builds monitor + logical monitor tuple structures.
  - `DisplayConfigMock.GetCurrentState()`: returns state signature-compatible tuple and injects duplicated monitors for built-ins.
  - `MonitorsChanged` signal emitted on timer; state cycles every 1s/5s based on index.
- **Dependencies**: `python3`, `gi`/`GLib`, `dbus-python`, GLib D-Bus main loop.
- **Integration role**: Works with `mock-build-and-run.sh` patch so portal code queries mock bus name instead of real Mutter.
- **Risks**:
  - D-Bus signature and tuple structure are brittle; upstream interface changes can silently break tests.
  - Time-based automatic cycling may create nondeterminism in manual UI validation.
  - Typos in human-visible labels (`"Build-in"`).
- **Study notes**: Confirm `GetCurrentState` schema matches consumer parsing in `displaystatetracker.c`; inspect how duplicated built-in monitors influence selection widget logic.

## `sources/desktop/xdg-desktop-portal-gnome/demo/follow-xdpg-log.sh`
- **Purpose**: Tail user-journal logs for `xdg-desktop-portal-gnome` in minimal output mode.
- **Important symbols/config**:
  - `journalctl --user -fu xdg-desktop-portal-gnome -o cat`.
- **Dependencies**: systemd journal availability in user session.
- **Integration role**: Observability helper during demo/manual testing flows.
- **Risks**: None major; assumes unit name is stable and service runs in user scope.
- **Study notes**: Useful paired with mock cycling to correlate monitor-change events and portal reactions.

## `sources/desktop/xdg-desktop-portal-gnome/demo/mock-build-and-run.sh`
- **Purpose**: Run demo against local build while substituting display config backend with mock service.
- **Important symbols/config**:
  - `name-override()` uses `sed -i` on `../src/displaystatetracker.c` replacing bus name suffix between real and `Mock`.
  - Starts `./display-config-mock.py` in background (`PID=$!`).
  - `trap 'name-override Mock ""' EXIT` reverts source edit.
  - Delegates build/run to `./build-and-run.sh "$@"`, then sends `TERM` to mock process.
- **Dependencies**: `bash`, `sed`, Python mock script, writable source tree.
- **Integration role**: Thin wrapper that mutates source, launches mock D-Bus provider, then uses normal build-and-run pipeline.
- **Risks**:
  - In-place source mutation is fragile; concurrent edits or dirty tree can produce unintended diffs.
  - Global string replacement may affect multiple occurrences unexpectedly.
  - If interrupted at bad time, source may remain patched despite trap edge cases.
- **Study notes**: Candidate hardening: temporary patch file / git restore guard, more targeted replacement, and robust process cleanup (`wait`, signal handling).

