# Research: sources/virtualization-containers/qemu/include/hw/input/stellaris_gamepad.h

Source group: `group-036390-41bd158ce957`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/input/adb-keys.h`
- **Purpose**: Defines canonical Apple Desktop Bus (ADB) Macintosh keycode constants used by QEMU input emulation.
- **Important symbols/config**: `ADB_KEY_*` enum values for alphanumerics, modifiers, keypad, navigation, function keys, media keys, and `ADB_KEY_POWER = 0x7f7f`.
- **Dependencies**: None (standalone constants header).
- **Integration role**: Shared translation table for components mapping host/input-layer events to legacy Mac ADB scancodes.
- **Risks**: Wrong constants silently produce incorrect guest key behavior; `ADB_KEY_POWER` uses atypical wide value vs many 8-bit codes; missing eject key indicates incomplete coverage.
- **Study notes**: Treat this as an ABI-like map; cross-check with ADB keyboard emulation paths before changing any value.

### `sources/virtualization-containers/qemu/include/hw/input/adb.h`
- **Purpose**: Core ADB bus/device interface for QEMU (device class contracts, bus state, polling/autopoll APIs).
- **Important symbols/config**:  
  `MAX_ADB_DEVICES`, `ADB_MAX_OUT_LEN`;  
  callbacks `ADBDeviceRequest`, `ADBDeviceHasData`;  
  QOM types `TYPE_ADB_DEVICE`, `TYPE_ADB_BUS`;  
  `ADBBusState` fields for device table, pending mask, polling index, status, autopoll timer/config;  
  APIs `adb_request`, `adb_poll`, autopoll control/register functions.
- **Dependencies**: QOM/device model (`qdev.h`, `object.h`), timers (`QEMUTimer` via included infra).
- **Integration role**: Contract between ADB controller/bus logic and concrete devices (keyboard/mouse); autopoll support enables periodic input servicing.
- **Risks**: Fixed device/output limits (`16`) can constrain extensions; autopoll block/unblock misuse may deadlock input delivery; callback lifetime/opaque ownership must match bus lifetime.
- **Study notes**: Follow request/poll semantics carefully (`buf=NULL` = poll). Review status bits and pending masks when debugging dropped ADB events.

### `sources/virtualization-containers/qemu/include/hw/input/hid.h`
- **Purpose**: Generic HID state abstraction for keyboard/pointer devices with queueing, idle handling, polling, and migration hooks.
- **Important symbols/config**:  
  kinds `HID_MOUSE`, `HID_TABLET`, `HID_KEYBOARD`;  
  queue constants `QUEUE_LENGTH=16`, ring macros;  
  `HIDState` union (`HIDMouseState`/`HIDKeyboardState`), idle timer, protocol, handler pointer;  
  APIs `hid_init/reset/free`, `hid_*_poll`, `hid_keyboard_write`;  
  migration descriptors/macros `vmstate_hid_*`, `VMSTATE_HID_*`.
- **Dependencies**: `ui/input.h`, timers, VM migration framework.
- **Integration role**: Reusable HID engine used by multiple virtual devices/controllers to normalize event buffering and guest report generation.
- **Risks**: Small queue can overflow under bursts; ring-index correctness is critical; migration layout coupling (`sizeof(HIDState)`) makes struct changes high risk.
- **Study notes**: For behavior issues, inspect event producer rate vs poll cadence and idle timer interactions.

### `sources/virtualization-containers/qemu/include/hw/input/i8042.h`
- **Purpose**: Interface/state for i8042 PS/2 controller emulation (ISA and MMIO variants), including IRQ routing and A20 signaling.
- **Important symbols/config**:  
  IRQ indexes `I8042_KBD_IRQ`, `I8042_MOUSE_IRQ`;  
  shared `KBDState` (controller regs, flags, pending data, embedded `PS2KbdState`/`PS2MouseState`, throttle timer, IRQ lines);  
  QOM types `TYPE_I8042`, `TYPE_I8042_MMIO`;  
  helper APIs `i8042_isa_mouse_fake_event`, `i8042_present`, `iapc_boot_arch_8042`;  
  named line `I8042_A20_LINE`.
- **Dependencies**: ISA/sysbus frameworks, PS/2 core, QOM resolution.
- **Integration role**: Central legacy keyboard/mouse controller for PC-style machines; informs ACPI boot architecture bit when present.
- **Risks**: Many state flags imply migration/compat complexity; IRQ/pending bookkeeping bugs can stall or duplicate input; `i8042_present()` global object-path lookup depends on machine composition.
- **Study notes**: Track differences between ISA and MMIO front-ends; debug with focus on pending/obdata/cbdata transitions and throttle behavior.

### `sources/virtualization-containers/qemu/include/hw/input/lasips2.h`
- **Purpose**: Definitions for LASI PS/2 controller/port emulation (HPPA-oriented LASI style split keyboard/mouse ports).
- **Important symbols/config**:  
  types `TYPE_LASIPS2`, `TYPE_LASIPS2_PORT`, `TYPE_LASIPS2_KBD_PORT`, `TYPE_LASIPS2_MOUSE_PORT`;  
  `LASIPS2Port` with per-port MMIO region, control/buffer state, loopback flag, IRQ;  
  top-level `LASIPS2State` with embedded kbd/mouse ports and shared interrupt status.
- **Dependencies**: sysbus, `PS2State` hierarchy, `hwaddr`/MemoryRegion APIs.
- **Integration role**: Bridges guest LASI register accesses to PS/2 device behavior and consolidated interrupt signaling.
- **Risks**: Embedded-port composition requires careful init order and parent pointers; per-port IRQ aggregation (`int_status`) is easy to mishandle; loopback behavior may diverge from hardware if not mirrored precisely.
- **Study notes**: Read realize/reset paths to understand how `ps2dev` is bound and how dual MMIO regions map onto port objects.

### `sources/virtualization-containers/qemu/include/hw/input/pl050.h`
- **Purpose**: State/class definitions for ARM PrimeCell PL050 keyboard/mouse interface emulation.
- **Important symbols/config**:  
  base `PL050State` (MMIO region, control/clock registers, last value, pending state, IRQ, `is_mouse` mode);  
  derived types `TYPE_PL050_KBD_DEVICE`, `TYPE_PL050_MOUSE_DEVICE` embedding `PS2KbdState`/`PS2MouseState`;  
  class `PL050DeviceClass` with `parent_realize`.
- **Dependencies**: sysbus, migration VM state infra, PS/2 core, IRQ framework.
- **Integration role**: ARM platform input controller frontend that speaks PL050 registers while delegating protocol details to PS/2 child state.
- **Risks**: Mode-dependent behavior (`is_mouse`) can cause mixed-path bugs; register semantics (`cr/clk/last/pending`) must match hardware timing expectations.
- **Study notes**: Compare keyboard vs mouse derived device realization to see how identical transport is specialized.

### `sources/virtualization-containers/qemu/include/hw/input/ps2.h`
- **Purpose**: Shared PS/2 keyboard/mouse device model definitions and public API for queueing, command handling, translation, and event injection.
- **Important symbols/config**:  
  mouse button masks;  
  `PS2_BUFFER_SIZE=256`;  
  `PS2Queue` ring with read/write/current-write pointers and count;  
  base `PS2State` + derived `PS2KbdState` (`scan_enabled`, translation, scancode set, modifiers) and `PS2MouseState` (status/resolution/rate/type/deltas/buttons);  
  APIs `ps2_write_*`, `ps2_read_data`, `ps2_queue_*`, translation control, fake event, empty check.
- **Dependencies**: sysbus/QOM object model and IRQ plumbing.
- **Integration role**: Foundational protocol engine reused by i8042, PL050, LASI PS/2, and other controllers.
- **Risks**: Queue/state-machine bugs affect many machines at once; translation/scancode-set handling is compatibility-sensitive; command path (`write_cmd`) race/order issues can corrupt guest-visible behavior.
- **Study notes**: Start debugging at queue operations and command parser transitions; this header indicates shared blast radius of any PS/2 changes.

### `sources/virtualization-containers/qemu/include/hw/input/stellaris_gamepad.h`
- **Purpose**: Simple virtual gamepad device mapping selected QEMU keycodes to GPIO output lines.
- **Important symbols/config**:  
  type `TYPE_STELLARIS_GAMEPAD`;  
  QOM property contract: `keycodes` array of `Q_KEY_*`;  
  state fields `num_buttons`, `irqs`, `keycodes`, `pressed`.
- **Dependencies**: sysbus/QOM core.
- **Integration role**: Input adapter for Stellaris-class boards/peripherals where button state is represented as GPIO assertions, not HID/PS2 streams.
- **Risks**: Property/order coupling is strict (IRQ index must match `keycodes` index); dynamic arrays require correct allocation/lifetime; key repeat/debounce semantics may be platform-sensitive.
- **Study notes**: Verify property parsing and GPIO export count together; mismatched array lengths would produce silent wiring errors.

