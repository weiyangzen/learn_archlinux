# Research: sources/virtualization-containers/qemu/tests/functional/avr/test_mega2560.py

Source group: `group-036831-c4ed0a713fa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/avr/meson.build`

- **Purpose**: Declares AVR system tests included in the “thorough” functional test set.
- **Important symbols/configuration**:
  - `tests_avr_system_thorough = ['mega2560', 'uno']`
  - Names map to corresponding Python test modules (`test_mega2560.py`, `test_uno.py`) via QEMU’s Meson test discovery conventions.
- **Dependencies**: Meson build/test infrastructure in QEMU; implicit dependency on matching test files existing and runnable.
- **Integration role**: Controls inclusion of AVR tests in broader CI/test matrix tiers (specifically the thorough suite).
- **Risks**:
  - Renaming test files/classes without updating this list can silently drop coverage or break suite selection.
  - Only two boards covered; AVR platform coverage remains narrow.
- **Study notes**:
  - Track how `tests_*_thorough` lists are consumed in top-level test orchestration to understand when these run in CI vs local.

## `sources/virtualization-containers/qemu/tests/functional/avr/test_mega2560.py`

- **Purpose**: Functional/integration test validating QEMU emulation for Arduino Mega 2560 (AVR6 class) using a FreeRTOS demo ELF.
- **Important symbols/configuration**:
  - `class AVR6Machine(QemuSystemTest)`
  - `ASSET_ROM = Asset(<github raw URL>, <sha256>)`
  - VM setup:
    - `self.set_machine('arduino-mega-2560-v3')`
    - `-bios <rom_path>`
    - `-nographic`
    - `self.vm.set_console()`
  - Assertion mechanism: `wait_for_console_pattern(...)` expecting a substring of repeating alphabet output.
- **Dependencies**:
  - `qemu_test` helpers: `QemuSystemTest`, `Asset`, `wait_for_console_pattern`
  - Network/download availability for external ELF asset (GitHub raw)
  - Hash pinning ensures binary integrity.
- **Integration role**:
  - End-to-end smoke check of machine model boot + serial console behavior under real firmware workload.
  - Acts as regression guard for AVR CPU/machine/console pathways.
- **Risks**:
  - External URL volatility or rate limits can cause flaky failures despite hash pinning.
  - Pattern check is coarse; may miss subtle timing/scheduling/emulation correctness bugs.
  - Reliance on continuous output can hide startup regressions if match appears late/non-deterministically.
- **Study notes**:
  - Compare with other architecture functional tests using `Asset` to understand shared anti-flake patterns.
  - Verify whether test framework has timeout defaults and how strict they are for slow hosts.

## `sources/virtualization-containers/qemu/tests/functional/avr/test_uno.py`

- **Purpose**: Functional test validating Arduino UNO emulation by booting an ELF that repeatedly prints `LED Blink`.
- **Important symbols/configuration**:
  - `class UnoMachine(QemuSystemTest)`
  - `ASSET_UNO = Asset(<github raw URL>, <sha256>)`
  - VM setup:
    - `self.set_machine('arduino-uno')`
    - `-bios <rom_path>`
    - `self.vm.set_console()`
  - Assertion: `wait_for_console_pattern(self, 'LED Blink')`
- **Dependencies**:
  - Same `qemu_test` infrastructure primitives.
  - External GitHub-hosted binary asset with fixed digest.
- **Integration role**:
  - Basic board-specific regression test for UNO machine model and console output path.
  - Complements Mega2560 test to provide minimal multi-board AVR coverage.
- **Risks**:
  - Same external artifact availability risk as Mega2560 test.
  - Test checks a single repeated string; limited behavioral depth.
  - No explicit `-nographic` here; behavior depends on test harness defaults for console/headless operation.
- **Study notes**:
  - Investigate why UNO test omits `-nographic` while Mega2560 includes it; confirm this is intentional and stable across environments.
  - Consider whether stronger assertions (multiple patterns, boot markers) are used elsewhere to reduce false positives.

