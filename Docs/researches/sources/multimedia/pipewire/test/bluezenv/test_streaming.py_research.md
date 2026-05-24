# Research: sources/multimedia/pipewire/test/bluezenv/test_streaming.py

Source group: `group-025665-756bcf0dea87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/test/bluezenv/__init__.py`
### Purpose
Empty package initializer for the `bluezenv` test package.

### Important Symbols / Configuration
No symbols, logic, or configuration defined.

### Dependencies
Implicit Python package mechanics only.

### Integration Role
Marks directory as importable package (or keeps compatibility with tooling that expects `__init__.py`).

### Risks
Low; no runtime behavior here.

### Study Notes
If package-level fixtures/helpers are ever added, this is a natural location for shared exports.


## `sources/multimedia/pipewire/test/bluezenv/conftest.py`
### Purpose
Defines shared pytest fixture logic for pairing two Bluetooth test hosts, with separate BR/EDR and LE pairing flows.

### Important Symbols / Configuration
- `paired_hosts(hosts, host_setup)`: chooses pairing mode by inspecting `Bluetoothd` plugin config (`ControllerMode = le`).
- `_pair_bredr(hosts)`: classic pairing flow via `bluetoothctl` (`scan`, `pairable`, `discoverable`, passkey confirmation).
- `_pair_le(hosts)`: LE pairing flow with fallback handling for unexpected legacy passkey path; emits warning when bug path appears.

### Dependencies
- `pytest` fixture system.
- `pytest_bluezenv.Bluetoothd` type checks.
- `hosts` and `host_setup` fixtures supplied externally by test infrastructure.
- `warnings` for surfacing LE pairing bug condition.

### Integration Role
Centralizes host pairing setup used by streaming tests, so protocol-specific tests can assume already-paired endpoints.

### Risks
- Tight coupling to `bluetoothctl` output strings/regex; format drift can break tests.
- LE path explicitly acknowledges nondeterministic behavior due to BlueZ/controller state at boot.
- Warning-based bug handling may hide intermittent infra regressions unless warnings are monitored.

### Study Notes
- Pairing mode detection is indirect (parsing plugin config text), not capability probing.
- LE branch has dual authentication handling (`Enter passkey` vs `Confirm passkey`) to tolerate known stack inconsistency.


## `sources/multimedia/pipewire/test/bluezenv/test_streaming.py`
### Purpose
End-to-end VM tests validating Bluetooth audio streaming through PipeWire/WirePlumber across A2DP, BAP unicast, BAP broadcast, and HFP roles.

### Important Symbols / Configuration
- `pytestmark = [pytest.mark.vm]`, `VM_MEM = "512M"`: VM-scoped tests with increased memory.
- `PipeWire(HostPlugin)`: core host plugin that:
  - Resolves executables (`pipewire`, `wireplumber`, `pw-dump`, `pw-play`, `pw-record`).
  - Enforces version gates (skip on missing/invalid/known-buggy versions).
  - Builds isolated runtime/config dirs under `/run`.
  - Writes WirePlumber drop-in config for `bluez5.roles` (+ optional extra config).
  - Launches daemons, waits for BlueZ UUID exposure and WirePlumber session service readiness.
  - Provides helpers: `pw_dump`, `pw_play`, `pw_record`, `pw_record_wait_signal`, lifecycle teardown.
- Host profiles:
  - `a2dp_host`, `bap_ucast_host`, `bap_bcast_src_host`, `bap_bcast_snk_host`, `hfp_hf_host`, `hfp_ag_host`.
- Tests:
  - `test_pipewire_a2dp`
  - `test_pipewire_bap_ucast`
  - `test_pipewire_bap_bcast`
  - `test_pipewire_hfp`
- `check_pipewire_devices_exist(...)`: polls `pw-dump` JSON for expected factory/device signatures per profile.

### Dependencies
- External binaries/processes: PipeWire, WirePlumber, pw tools.
- BlueZ via D-Bus (`dbus.SystemBus`, Adapter UUID/property checks).
- `pytest_bluezenv` framework plugins/utilities (`HostPlugin`, `host_config`, `Bluetoothd`, `Bluetoothctl`, `DbusSession`, `wait_until`, `mainloop_wrap`, etc.).
- Threading + subprocess I/O for synthetic audio playback/record detection.

### Integration Role
Acts as integration validation layer between BlueZ transport states and PipeWire media graph creation/stream routing inside VM-based multi-host testbed.

### Risks
- Known flakiness documented in comments:
  - LE secure-connections state inconsistencies.
  - BAP broadcast race/timeout issues (BlueZ D-Bus timeout + WirePlumber startup timing).
  - Required wait before `transport.select` due to state-machine bug.
- Brittle readiness checks rely on specific JSON fields and object model from `pw-dump`.
- Broad `except:` blocks in readiness polling can mask root causes.
- Potential environment variable typo/overwrites (`XDG_STATE_HOME` assigned twice; `XDG_RUNTIME_HOME` nonstandard vs `XDG_RUNTIME_DIR`), though tests may still pass due to explicit `PIPEWIRE_RUNTIME_DIR`.

### Study Notes
- Test success criterion is pragmatic: any non-zero captured audio byte indicates signal path alive (not bit-perfect validation).
- Version filtering embeds historical compatibility knowledge; useful baseline for CI environment pinning.
- Role/UUID mapping is central: each profile’s expected BlueZ service UUIDs gate daemon readiness before streaming assertions.

