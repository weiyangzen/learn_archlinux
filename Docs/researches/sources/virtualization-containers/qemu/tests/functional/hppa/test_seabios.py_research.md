# Research: sources/virtualization-containers/qemu/tests/functional/hppa/test_seabios.py

Source group: `group-036833-79e3e481b00c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/hppa/meson.build`
- **Purpose**: Registers HPPA functional tests into Meson test groupings for system emulation.
- **Important symbols/config**:
  - `tests_hppa_system_quick = ['seabios']`: fast sanity coverage.
  - `tests_hppa_system_thorough = ['cdboot']`: slower/deeper boot-path coverage.
- **Dependencies**: Consumed by QEMU’s Meson test discovery logic; assumes corresponding Python test modules exist and are named consistently.
- **Integration role**: Controls CI/runtime tiering (quick vs thorough), affecting when each HPPA test runs.
- **Risks**:
  - Misclassification can hurt CI signal quality (slow test in quick set or weak coverage in quick path).
  - Name drift between Meson entries and test files can silently drop coverage.
- **Study notes**: Useful entry point for understanding which HPPA behaviors are considered smoke checks vs extended validation.

### `sources/virtualization-containers/qemu/tests/functional/hppa/test_cdboot.py`
- **Purpose**: Validates HPPA CD-ROM boot/firmware update flow on machine `B160L`, including interactive console commands.
- **Important symbols/config**:
  - `HppaCdBoot(QemuSystemTest)`: test class.
  - `ASSET_CD`: external firmware/CD image URL + pinned SHA256 checksum.
  - `test_cdboot()` sequence:
    - sets machine `B160L`
    - boots from `-cdrom` with `-boot d` and `-no-reboot`
    - asserts console patterns (`Unrecognized MODEL TYPE = 502`, `UPDATE PAUSED>`, etc.)
    - sends commands via `exec_command_and_wait_for_pattern` (`exit`, `ls`) and checks responses.
- **Dependencies**:
  - `qemu_test` helpers: `QemuSystemTest`, `Asset`, console wait/command functions.
  - Network/download availability for GitHub-hosted artifact.
  - Exact firmware console text emitted by emulation/firmware.
- **Integration role**: Thorough HPPA functional coverage for boot media handling and monitor/firmware interaction, beyond simple BIOS banner checks.
- **Risks**:
  - **High fragility** to output-string changes (firmware wording, timing).
  - External asset host availability and content immutability (checksum mitigates integrity, not availability).
  - Interactive prompt transitions can be timing-sensitive.
- **Study notes**:
  - Good reference for writing command/response console-driven tests in QEMU functional suite.
  - `-no-reboot` is intentional to keep post-action output observable.

### `sources/virtualization-containers/qemu/tests/functional/hppa/test_seabios.py`
- **Purpose**: Smoke-tests SeaBIOS boot banners for both 32-bit and 64-bit HPPA machine models.
- **Important symbols/config**:
  - `HppaSeabios(QemuSystemTest)`.
  - `timeout = 5`: short test budget, indicating expected quick boot output.
  - `MACH_BITS = {'B160L': 32, 'A400': 64}`: model-to-arch-width mapping.
  - `boot_seabios()`: shared routine asserting:
    - `SeaBIOS PA-RISC {bits}-bit Firmware`
    - `Emulated machine: HP {mach} ({bits}-bit`
  - `test_hppa_32()` and `test_hppa_64()` select machines and invoke shared flow.
- **Dependencies**:
  - `qemu_test` framework and console pattern matcher.
  - SeaBIOS output format stability and HPPA machine support in target QEMU build.
- **Integration role**: Quick-tier HPPA sanity check ensuring both machine classes boot far enough to emit expected firmware identity.
- **Risks**:
  - Banner text coupling can cause false failures on benign formatting/version changes.
  - Tight timeout may intermittently fail on slow CI hosts.
- **Study notes**:
  - Clear template for parameterized multi-machine boot checks.
  - Mapping-driven design (`MACH_BITS`) avoids duplicated assertion strings and keeps bitness expectations explicit.

