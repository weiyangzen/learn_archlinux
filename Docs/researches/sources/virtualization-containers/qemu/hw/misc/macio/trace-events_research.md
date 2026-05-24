# Research: sources/virtualization-containers/qemu/hw/misc/macio/trace-events

Source group: `group-036280-59cdc0a70af6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/Kconfig`
- **Purpose:** Declares feature toggles for MacIO subdevices: `CUDA`, `MAC_PMU`, `MAC_DBDMA`, `MACIO_GPIO`.
- **Important symbols/config:** All are `bool` configs; no defaults or dependencies expressed here, so higher-level Kconfig decides selection.
- **Integration role:** Drives conditional compilation in `meson.build` (`CONFIG_*` gates).
- **Risks:** Minimal locally; mismatch risk exists if build logic references a config not selected upstream.
- **Study notes:** Trace where these symbols are selected in machine/target Kconfig to understand which Mac models get CUDA vs PMU paths.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/cuda.c`
- **Purpose:** Emulates PowerMac CUDA microcontroller behavior (ADB transport, RTC/time commands, reset/power control) via a MOS6522-backed interface.
- **Important symbols/config:** Handshake bits `TREQ/TACK/TIP` (active-low semantics), packet types (`ADB_PACKET`, `CUDA_PACKET`, etc.), `RTC_OFFSET`, `CUDA_TIMER_FREQ`, property `timebase-frequency`.
- **Dependencies:** MOS6522 core, ADB bus APIs, QEMU timers/clocks, migration VMState, system reset/shutdown, tracing/logging.
- **Integration role:** Registered as `TYPE_CUDA` + `TYPE_MOS6522_CUDA`; mapped as MMIO in MacIO (`0x16000` in `macio.c`); IRQ passed through parent SysBus.
- **Risks:** Protocol state is edge-sensitive and partially recursive (`cuda_receive_packet_from_host()` can re-enter `cuda_update()`); timing assumptions (`sr_delay_ns`, timebase math) are guest-sensitive; several commands are stub/log-only.
- **Study notes:** Review `hw/misc/macio/cuda.h` for state layout and command IDs; compare timer calibration comments with PPC guest boot behavior for TCG/KVM differences.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/gpio.c`
- **Purpose:** Emulates NewWorld MacIO GPIO block and exposes limited external interrupt behavior.
- **Important symbols/config:** Register bits `OUT_DATA/IN_DATA/OUT_ENABLE`; MMIO map has 8 level bytes + 36 GPIO control bytes; implemented interrupt semantics hardcoded for GPIO 1 and 9.
- **Dependencies:** SysBus device/IRQ, NMI interface, migration VMState, logging/tracing.
- **Integration role:** `TYPE_MACIO_GPIO`; wired in NewWorld+PMU flow to OpenPIC ext IRQ lines; also used as PMU-linked GPIO object.
- **Risks:** Most GPIO lines unimplemented (`LOG_UNIMP`); polarity/trigger decoding is hardwired instead of MPIC-config-driven; write behavior ignores level-register writes silently.
- **Study notes:** Check platform docs and OpenPIC wiring to validate GPIO polarity assumptions; inspect `macio_set_gpio()` callers (notably PMU) for interrupt correctness.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/mac_dbdma.c`
- **Purpose:** Emulates Apple descriptor-based DMA engine with per-channel command execution and callback-driven device transfer.
- **Important symbols/config:** Command decode path (`NOP/STOP/OUTPUT/INPUT/LOAD_WORD/STORE_WORD`), condition logic (`WAIT/INTR/BRANCH` selectors), channel status control (`RUN/ACTIVE/PAUSE/FLUSH/WAKE/DEAD/BT`), BH scheduler via `DBDMA_kick`.
- **Dependencies:** `hw/ppc/mac_dbdma.h` structures/constants, system DMA memory APIs, IRQ framework, migration VMState, bottom halves/main loop.
- **Integration role:** `TYPE_MAC_DBDMA`; MMIO subregion at MacIO BAR `0x08000`; channels later bound by clients (IDE, etc.) through `DBDMA_register_channel`.
- **Risks:** Complex state transitions in control/status handling can cause guest-driver-visible races if callbacks misbehave; unassigned channels only log errors; invalid key handling partly coerces to `KEY_SYSTEM`.
- **Study notes:** Read `mac_dbdma.h` for bit definitions and channel count; inspect client drivers’ `rw/flush` callbacks to understand end-to-end DMA completion behavior.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/macio.c`
- **Purpose:** Top-level PCI MacIO bridge device composition for OldWorld/NewWorld PowerMac variants.
- **Important symbols/config:** `ESCC_CLOCK`; `has-pmu`/`has-adb` (NewWorld props); `frequency` property passed into CUDA timebase; BAR layout setup (DBDMA, ESCC + legacy alias, PIC, CUDA/PMU, IDE, timer, GPIO, NVRAM).
- **Dependencies:** PCI core, child devices (DBDMA, ESCC, IDE, Heathrow/OpenPIC, CUDA/PMU/GPIO/NVRAM), migration VMState, QOM object wiring.
- **Integration role:** Defines abstract `TYPE_MACIO` plus concrete `TYPE_OLDWORLD_MACIO` and `TYPE_NEWWORLD_MACIO`; central wiring point for IRQ topology and memory map.
- **Risks:** Machine correctness depends on precise address/IRQ mapping; runtime path split between PMU and CUDA can diverge feature behavior; timer region is lightweight emulation (limited registers).
- **Study notes:** Cross-check board/machine code that instantiates MacIO and sets `frequency`, `has-pmu`, `has-adb`; validate guest expectations for old/new world register maps.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/meson.build`
- **Purpose:** Build composition for MacIO sources with config-based inclusion.
- **Important symbols/config:** Always builds `macio.c`; conditionally adds `cuda.c`, `gpio.c`, `mac_dbdma.c`, `pmu.c` by `CONFIG_*`; exported via `system_ss` when `CONFIG_MACIO`.
- **Dependencies:** Meson source sets + Kconfig-generated `CONFIG_*`.
- **Integration role:** Enforces modular build of MacIO subcomponents per target config.
- **Risks:** Config skew can silently exclude required subdevices for a machine type.
- **Study notes:** Verify target `.mak`/Kconfig chain for `CONFIG_MACIO` and children to prevent missing symbols at runtime.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/pmu.c`
- **Purpose:** Emulates PowerMac PMU (VIA/MOS6522-based) including command protocol, ADB mediation, RTC, power/reset, and PMU interrupt signaling via GPIO.
- **Important symbols/config:** Handshake bits `TREQ/TACK` (active-low), `RTC_OFFSET`, `VIA_TIMER_FREQ`, PMU command handler table (`PMUCmdHandlers`), command state machine (`pmu_state_idle/cmd/rsp`), `has-adb` property.
- **Dependencies:** MOS6522 core, ADB bus APIs, MacIO GPIO link property (`gpio`), timers/clocks, migration VMState (with optional ADB subsection), reset/shutdown APIs.
- **Integration role:** Registered as `TYPE_VIA_PMU` and paired `TYPE_MOS6522_PMU`; instantiated in NewWorld path when `has_pmu`, mapped at MacIO `0x16000`, IRQ wired to OpenPIC.
- **Risks:** Protocol correctness depends on strict register-B edge sequencing and dynamic lengths (`cmdlen/rsplen` including `-1` variable-length mode); many commands are partial/stubbed; interrupt behavior is coupled to GPIO line 1 polarity.
- **Study notes:** Inspect `pmu.h` tables (`pmu_data_len`, command enums, interrupt bits) for full protocol contract; compare with guest OpenPMU/OpenBIOS behavior for compatibility gaps.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/trace-events`
- **Purpose:** Declares tracepoints for CUDA, MacIO timer, GPIO, and PMU protocol paths.
- **Important symbols/config:** High-value probes include CUDA packet I/O, PMU command dispatch/protocol state, GPIO IRQ assert/deassert, timer reads/writes.
- **Dependencies:** QEMU trace backend generation; consumed by `trace.h`.
- **Integration role:** Debug/observability layer for handshake issues and guest-driver interactions.
- **Risks:** No runtime logic risk, but missing tracepoints in DBDMA means DMA debugging relies on ad-hoc debug macros instead.
- **Study notes:** Enable these events during guest boot/power/ADB tests to correlate protocol transitions with IRQ activity.

## FILE: `sources/virtualization-containers/qemu/hw/misc/macio/trace.h`
- **Purpose:** Includes generated trace header `trace/trace-hw_misc_macio.h`.
- **Important symbols/config:** Single include glue point used by source files with `trace_*` calls.
- **Dependencies:** Build-time trace generation.
- **Integration role:** Connects `trace-events` declarations to C callsites.
- **Risks:** Build/config mismatch in tracing pipeline would surface as missing symbol compile errors.
- **Study notes:** Standard QEMU trace include pattern; nothing device-specific beyond module name.

