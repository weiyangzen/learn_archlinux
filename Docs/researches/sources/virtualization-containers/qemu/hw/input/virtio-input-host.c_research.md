# Research: sources/virtualization-containers/qemu/hw/input/virtio-input-host.c

Source group: `group-036257-3ea454a3908d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/input/Kconfig`
- **Purpose:** Build-time feature switches for input backends/devices in `hw/input`.
- **Important symbols/config:** `ADB`, `PCKBD`, `PL050`, `PS2`, `STELLARIS_GAMEPAD`, `VIRTIO_INPUT`, `VIRTIO_INPUT_HOST`, `VHOST_USER_INPUT`, `LASIPS2`; notable deps/selects: `PCKBD -> ISA_BUS + select PS2`, `PL050 -> select PS2`, `LASIPS2 -> select PS2`, `VIRTIO_INPUT*` depend on virtio/linux/vhost-user.
- **Dependencies/integration:** Drives meson `CONFIG_*` conditionals; ensures PS/2 core is included when frontends require it.
- **Risks:** Mis-set deps can compile devices without required buses; defaults `y` for virtio input features may unintentionally widen build surface.
- **Study notes:** Start here to understand which source files are expected in a given machine target.

## `sources/virtualization-containers/qemu/hw/input/adb-internal.h`
- **Purpose:** Shared ADB protocol constants + migration symbol export for ADB device base state.
- **Important symbols/config:** Command nibbles (`ADB_FLUSH`, `ADB_WRITEREG`, `ADB_READREG`), device commands (`CHANGE_ID*`, `SELF_TEST`), default device IDs (`ADB_DEVID_*`), `extern vmstate_adb_device`.
- **Dependencies/integration:** Included by `adb.c`, `adb-kbd.c`, `adb-mouse.c`; keeps command semantics consistent.
- **Risks:** Magic-number protocol contract; any mismatch with device handlers breaks guest driver behavior.
- **Study notes:** Useful lookup header for decoding ADB request paths.

## `sources/virtualization-containers/qemu/hw/input/adb-kbd.c`
- **Purpose:** ADB keyboard device implementation (QOM type + event translation + ADB register protocol).
- **Important symbols/config:** `KBDState` ring buffer (`data[128]`, `rptr/wptr/count`), `qcode_to_adb_keycode[]`, `adb_kbd_request()`, `adb_kbd_poll()`, `vmstate_adb_kbd`.
- **Dependencies/integration:** Receives QEMU key events via `QemuInputHandler`; plugs into `ADBDeviceClass` (`devreq`, `devhasdata`); uses base `vmstate_adb_device`.
- **Risks:** Buffer overflow is handled by dropping new keycodes silently; handler differences only partially modeled (`FIXME` notes); power key special-case encoding can be fragile.
- **Study notes:** Track path: UI key event -> qcode map -> ring buffer -> ADB `READREG 0` response.

## `sources/virtualization-containers/qemu/hw/input/adb-mouse.c`
- **Purpose:** ADB mouse implementation with polled motion/button reporting.
- **Important symbols/config:** `MouseState` (`dx/dy/dz`, button state), `adb_mouse_poll()`, `adb_mouse_request()`, MacOS9 invalid-length workaround in reg3 write path, `vmstate_adb_mouse`.
- **Dependencies/integration:** Input events from `QemuInputHandler`; ADB protocol surface via `ADBDeviceClass`; uses PS-like relative motion accumulation with clamp to ±63.
- **Risks:** Motion saturates per poll (large deltas chunked); unsupported handlers ignored; reg-write length sensitivity is compatibility-critical.
- **Study notes:** Compare with keyboard: mouse is entirely host-polled, no async push path.

## `sources/virtualization-containers/qemu/hw/input/adb.c`
- **Purpose:** ADB bus core: routing requests to device addresses, autopoll scheduling, and bus/device QOM registration.
- **Important symbols/config:** `do_adb_request()`, `adb_request()`, `adb_poll()`, autopoll controls (`*_enabled/rate_ms/mask/block`), `vmstate_adb_bus`, `vmstate_adb_device`.
- **Dependencies/integration:** Parent infrastructure for ADB keyboard/mouse devices; uses QEMU timers and migration APIs; `autopoll_cb` hooks machine-specific bus servicing.
- **Risks:** `adb_request()` asserts `autopoll_blocked`; call-order mistakes can abort; missing device returns timeout-like status (`ADB_RET_NOTPRESENT`) that guests must tolerate.
- **Study notes:** Understand pending bitmap/status semantics before changing ADB timing behavior.

## `sources/virtualization-containers/qemu/hw/input/hid.c`
- **Purpose:** Generic HID event queueing/translation for keyboard/mouse/tablet, plus idle handling and migration state.
- **Important symbols/config:** `hid_usage_keys[]`, pointer event queue compression (`hid_pointer_sync`), keyboard state machine (`hid_keyboard_process_keycode`), polling APIs (`hid_pointer_poll`, `hid_keyboard_poll`), `vmstate_hid_*`.
- **Dependencies/integration:** Shared by USB/virtio and other HID-style frontends; relies on QEMU input events, timers, LED APIs.
- **Risks:** Queue full drops fidelity; complex modifier/state-machine logic around E0/E1 sequences is error-prone; wheel direction inversion is intentional but surprising.
- **Study notes:** This is core reusable HID logic, not a bus controller; check kind-specific behavior (`HID_MOUSE` vs `HID_TABLET`).

## `sources/virtualization-containers/qemu/hw/input/lasips2.c`
- **Purpose:** HP LASI PS/2 controller emulation with two internal ports (kbd/mouse), MMIO registers, and IRQ aggregation.
- **Important symbols/config:** Register enums (`REG_PS2_*`), control/status bits (`LASIPS2_CONTROL_*`, `LASIPS2_STATUS_*`), `lasips2_reg_read/write()`, nested QOM types (`TYPE_LASIPS2_*`), `vmstate_lasips2*`.
- **Dependencies/integration:** Wraps PS/2 child devices (`TYPE_PS2_KBD_DEVICE`, `TYPE_PS2_MOUSE_DEVICE`); sysbus MMIO + GPIO irq plumbing; big-endian MMIO.
- **Risks:** Loopback/diagnostic mode semantics are subtle; unknown registers only log unimplemented; typo comments (“integreal”) hint low polish in edge docs.
- **Study notes:** Read alongside `ps2.c`; LASI layer mostly transports bytes/IRQs and status bits.

## `sources/virtualization-containers/qemu/hw/input/meson.build`
- **Purpose:** Build wiring for all `hw/input` units.
- **Important symbols/config:** `system_ss.add(...)` with `when: 'CONFIG_*'`; unconditional `hid.c`, conditional ADB/PS2/PL050/PCKBD/virtio/LASIPS2.
- **Dependencies/integration:** Direct consumer of Kconfig-generated `CONFIG_*`; defines compilation inclusion boundaries.
- **Risks:** Build omissions here cause link/type registration gaps even if code exists.
- **Study notes:** Cross-check this file whenever adding new input backend source files.

## `sources/virtualization-containers/qemu/hw/input/pckbd.c`
- **Purpose:** i8042 controller emulation for ISA/MMIO variants, bridging PS/2 keyboard/mouse to legacy PC interfaces.
- **Important symbols/config:** Controller command/status/mode/outport constants; IRQ arbitration (`kbd_update_irq*`); command/data handlers (`kbd_write_command`, `kbd_write_data`, `kbd_read_data`); migration (`vmstate_kbd*`); device types `TYPE_I8042` and `TYPE_I8042_MMIO`.
- **Dependencies/integration:** Embeds PS/2 child devices from `ps2.c`; integrates ISA ports (`0x60/0x64`), ACPI AML exposure, A20/reset lines, optional throttle timer.
- **Risks:** Legacy-compat state is complex (extended-state vs compat flags); IRQ/pending logic sensitive to ordering; guest-reset side effects from output-port writes.
- **Study notes:** Key file for x86 input boot paths and migration compatibility.

## `sources/virtualization-containers/qemu/hw/input/pl050.c`
- **Purpose:** ARM PrimeCell PL050 keyboard/mouse interface emulation over PS/2 child devices.
- **Important symbols/config:** PL050 status bits, register handlers (`pl050_read/write`), IRQ level logic (`pl050_update_irq`), type hierarchy (`TYPE_PL050`, `TYPE_PL050_*_DEVICE`), `vmstate_pl050`.
- **Dependencies/integration:** Sysbus MMIO device; hooks downstream PS/2 irq through named GPIO input; keyboard and mouse concrete subclasses instantiate PS/2 children.
- **Risks:** Several `???` comments indicate partially modeled behavior (TX interrupt/enable semantics); parity/status behavior may diverge from hardware edge cases.
- **Study notes:** Good example of a thin controller wrapper over common PS/2 core.

## `sources/virtualization-containers/qemu/hw/input/ps2.c`
- **Purpose:** Core PS/2 keyboard and mouse protocol emulation, event handling, command/reply queues, and migration-safe state.
- **Important symbols/config:** Queue primitives (`ps2_queue*`, command-reply queue `cwptr`), keyboard command FSM (`ps2_write_keyboard`), mouse command FSM + IMPS/IMEX detection (`ps2_write_mouse`), scancode translation (`translate_table`, scancode sets 1/2/3), `vmstate_ps2_*`.
- **Dependencies/integration:** Backend for i8042, PL050, LASIPS2; consumes `ui/input` events and emits IRQ/data to controllers.
- **Risks:** Many protocol corner cases (Pause/PrintScreen combos, translation state, wrap/remote modes); queue overflow silently drops data; migration sanitization is critical to avoid corrupted queues.
- **Study notes:** Central protocol file; most controller bugs manifest as interactions here.

## `sources/virtualization-containers/qemu/hw/input/stellaris_gamepad.c`
- **Purpose:** Simple key-to-GPIO gamepad emulation for Stellaris-like boards.
- **Important symbols/config:** `keycodes` property array, `pressed[]` state, per-button IRQ outputs, `vmstate_stellaris_gamepad`.
- **Dependencies/integration:** Registers key input handler; each matched qcode toggles corresponding GPIO line.
- **Risks:** Requires `keycodes` configuration at realize time; no debouncing/advanced mapping beyond direct key match.
- **Study notes:** Minimal input bridge, useful contrast versus protocol-heavy devices.

## `sources/virtualization-containers/qemu/hw/input/trace-events`
- **Purpose:** Tracepoint declarations for input subsystem components in this directory.
- **Important symbols/config:** Namespaced events for ADB, pckbd, ps2, hid, virtio-input queue-full, LASIPS2 register/irq tracing.
- **Dependencies/integration:** Generates `trace/trace-hw_input.h`, consumed via local `trace.h`.
- **Risks:** Missing/low-granularity tracepoints make protocol debugging harder; format mismatches break trace generation.
- **Study notes:** First stop when instrumenting runtime behavior without invasive code changes.

## `sources/virtualization-containers/qemu/hw/input/trace.h`
- **Purpose:** Local include shim to generated trace header.
- **Important symbols/config:** `#include "trace/trace-hw_input.h"`.
- **Dependencies/integration:** Included by source files to call `trace_*` functions declared from `trace-events`.
- **Risks:** Minimal; depends on build system generating trace header correctly.
- **Study notes:** No logic here; just glue.

## `sources/virtualization-containers/qemu/hw/input/virtio-input-hid.c`
- **Purpose:** Virtio-input HID frontend implementations (keyboard/mouse/tablet/multitouch) mapping QEMU input events to Linux evdev semantics.
- **Important symbols/config:** Event maps (`keymap_button`, `axismap_*`), config bitmap helper `virtio_input_extend_config()`, shared handlers (`virtio_input_handle_event/sync`), HID base class with LED status handling, concrete types `TYPE_VIRTIO_*`.
- **Dependencies/integration:** Built atop `virtio-input.c`; relies on Linux input constants and QEMU input handler registration/binding (`display`, `head` properties).
- **Risks:** Unmapped keys/buttons only print to stderr; report correctness depends on sync events; config bitmap generation must match guest expectations.
- **Study notes:** This is the virtual-device personality layer; transport/queueing is in `virtio-input.c`.

## `sources/virtualization-containers/qemu/hw/input/virtio-input-host.c`
- **Purpose:** Host evdev passthrough virtio-input device.
- **Important symbols/config:** `evdev` required property, `virtio_input_host_realize()` (open/ioctl/grab/config export), fd handler `virtio_input_host_event()`, status writeback `virtio_input_host_handle_status()`, `unmigratable` VMState.
- **Dependencies/integration:** Linux-only (`ioctl` evdev APIs); extends base `VirtIOInput`; creates virtio capability config dynamically from host device bits.
- **Risks:** Requires exclusive EVIOCGRAB (can fail in multi-consumer setups); security/permission sensitive; explicitly not migratable.
- **Study notes:** Useful for low-latency passthrough, but operational constraints are host-environment heavy.

## `sources/virtualization-containers/qemu/hw/input/virtio-input.c`
- **Purpose:** Core virtio-input transport/device framework (queues, config space select/subselect, lifecycle, migration).
- **Important symbols/config:** `virtio_input_send()` batching until `EV_SYN/SYN_REPORT`, status queue handler, config list APIs (`find/add/init/idstr`), feature/status/reset hooks, `vmstate_virtio_input`.
- **Dependencies/integration:** Base class for HID and host variants; interfaces with virtqueue API and virtio device class ops.
- **Risks:** If event virtqueue is full, whole pending report is rolled back and dropped; active-state transitions gate all input.
- **Study notes:** Understand this file before touching any virtio-input subtype behavior.

