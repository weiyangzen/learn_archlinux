# Research: sources/gaming/wine/dlls/dinput/tests/dinput_test.h

Source group: `group-018742-bc6ed684f692`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dinput/tests/Makefile.in`
**Purpose**
- Defines build/test composition for `dinput.dll` test suite and auxiliary kernel-style test drivers used by those tests.

**Important symbols / configuration**
- `TESTDLL = dinput.dll`
- `IMPORTS = dinput dinput8 ole32 ... winmm` ties tests to COM, HID, setup, crypto, and user-input subsystems.
- Native-style driver targets:
  - `driver_bus_IMPORTS = winecrt0 ntoskrnl hal`
  - `driver_hid_IMPORTS = winecrt0 ntoskrnl hal hidclass`
  - `driver_hid_poll_IMPORTS = ...`
- Driver link flags: `-nodefaultlibs -nostartfiles -Wl,--subsystem,native` indicate kernel/native test binaries, not normal user DLLs.
- `SOURCES` includes API tests plus HID/bus simulation sources (`driver_bus.c`, `driver_hid*.c`).

**Dependencies**
- Wine test infra and Win32/COM DirectInput stacks.
- Wine kernel driver emulation path (`ntoskrnl`, `hidclass`) for synthetic HID device scenarios.

**Integration role**
- Connects user-mode DirectInput API tests with native test drivers so tests can validate real event/IOCTL paths, not only high-level COM behavior.

**Risks**
- Build/link fragility if native driver flags or imports drift.
- Platform-specific behavior differences can surface as flakiness in mixed user/kernel simulation tests.

**Study notes**
- Read this first to understand why both user-mode tests and native driver artifacts are built together.

---

## `sources/gaming/wine/dlls/dinput/tests/device8.c`
**Purpose**
- Large behavioral test suite for DirectInput device semantics across legacy (`<0x800`) and DirectInput8 (`0x800`) paths, including keyboard/mouse object model, properties, data formats, action mapping, raw input registration, and synthetic HID injection.

**Important symbols / configuration**
- `DIRECTINPUT_VERSION 0x0800`, but tests explicitly call versions `0x300/0x500/0x700/0x800`.
- Core helpers:
  - `create_dinput_device()`, `direct_input_create()`
  - `create_foreground_window_()` + `flush_events()` for focus-sensitive acquisition tests
  - `activate_keyboard_layout()` for locale-dependent DIK/scancode checks
- Major test clusters:
  - Interface/COM coverage: `test_QueryInterface()`, `check_device_query_interface()`
  - Data layout edge cases: `test_overlapped_format()` with custom `DIDATAFORMAT`s
  - Raw input takeover behavior: `test_mouse_keyboard()`
  - Event and property semantics: `test_keyboard_events()`, `test_appdata_property()`
  - Deep device contract validation:
    - `test_sys_mouse()`
    - `test_sys_keyboard()`
    - `test_sys_keyboard_action_format()`
  - HID emulation + message pipeline:
    - `test_hid_mouse()`
    - `test_hid_keyboard()`
    - `test_hid_touch_screen()`
- Uses many `todo_wine` / `flaky_wine_if` guards to encode known Wine-vs-Windows deltas and focus race conditions.

**Dependencies**
- Win32 input/message APIs (`keybd_event`, `mouse_event`, window proc hooks, `RegisterRawInputDevices`).
- DirectInput COM interfaces (`IDirectInput*`, `IDirectInputDevice*`).
- Shared test framework in `dinput_test.h` for bus/HID control (`bus_send_hid_input`, `hid_device_start`, etc.).
- HID usage constants from `hidusage.h`, `wine/hid.h`.

**Integration role**
- Acts as end-to-end conformance layer: validates DirectInput API surface against expected Windows behavior, and drives synthetic HID devices through the custom bus driver to test low-level event translation.

**Risks**
- High flake potential from focus/timing (`Acquire` async, window manager interference).
- Locale-dependent assertions (keyboard layouts) can fail under unexpected host config.
- Heavy reliance on ordering/queue semantics in asynchronous event paths.
- Some expected values are intentionally conditional (`todo_wine`), so regressions can hide behind TODO fences if not tracked.

**Study notes**
- Read by functional blocks, not linearly.
- Track version branches (`version < 0x800`) carefully; many expected HRESULTs differ by API generation.
- Use this file as canonical reference for Wine’s current “known divergence” map from Windows for dinput8 devices.

---

## `sources/gaming/wine/dlls/dinput/tests/dinput.c`
**Purpose**
- API contract tests for DirectInput object creation/versioning/interface negotiation and device enumeration semantics across many historical DirectInput versions.

**Important symbols / configuration**
- Version matrix: `dinput_versions[] = {0x0300 ... 0x0800}`.
- Interface sets:
  - `dinput7_interfaces[]`
  - `dinput8_interfaces[]`
- Creation/initialization test groups:
  - `test_CoCreateInstance()`
  - `test_DirectInputCreate()`
  - `test_DirectInputCreateEx()`
  - `test_DirectInput8Create()`
  - `test_Initialize()`
- COM/interface behavior:
  - `test_QueryInterface()`
- Device/basic API behavior:
  - `test_CreateDevice()`, `test_EnumDevices()`, `test_GetDeviceStatus()`, `test_RunControlPanel()`
- Higher-level features:
  - `test_DirectInputJoyConfig8()`
  - `test_EnumDevicesBySemantics()` (+ action-map callback flows, user ownership flags)

**Dependencies**
- DirectInput / DirectInput8 COM classes and interfaces.
- Wine test harness macros and context helpers.
- `dinput_test.h` shared globals/init.

**Integration role**
- Provides broad API-level compatibility coverage complementary to `device8.c`’s device-behavior depth; this file emphasizes HRESULT/parameter/version correctness and interface surface validity.

**Risks**
- Dense expected-HRESULT tables are easy to regress when refactoring creation paths.
- Legacy-version behavior (`DIERR_BETADIRECTINPUTVERSION`, `DIERR_OLDDIRECTINPUTVERSION`) is nuanced and brittle.
- Some Wine deviations are marked `todo_wine`, requiring careful interpretation of failures.

**Study notes**
- The table-driven test arrays are the key artifact; treat them as executable compatibility spec.
- Compare this with `device8.c` when diagnosing whether a break is “factory/COM” vs “runtime device behavior.”

---

## `sources/gaming/wine/dlls/dinput/tests/dinput_test.h`
**Purpose**
- Shared test framework header for DirectInput/HID driver-backed tests: declarations, constants, assertion helpers, IOCTL wrappers, and utility macros.

**Important symbols / configuration**
- Test identity constants:
  - `EXPECT_VIDPID`
  - `default_attributes`, `expect_path*`, `expect_guid_product`
- Shared globals:
  - `extern HINSTANCE instance;`
  - `extern BOOL localized;`
- Driver control API:
  - `hid_device_start_`, `hid_device_stop`, `bus_device_start/stop`
  - `set_hid_expect_`, `wait_hid_expect_`, `send_hid_input_`, `wait_hid_input_`
- Synchronization/window helpers:
  - `msg_wait_for_events_`
  - `create_foreground_window_`
- Assertion/check macros:
  - `check_member`, `check_member_guid`, `check_member_wstr`
  - `ok_eq`, `ok_ne`, `ok_ret`, `ok_hr`

**Dependencies**
- Win32 base + NT/WDM/HID headers (`wdm.h`, `hidsdi.h`, `hidport.h`).
- `driver_hid.h` custom structures/IOCTL contracts.
- Wine test infra (`ok`, `todo_wine`, debug helpers).

**Integration role**
- Contract layer between user-mode test code (`device8.c`, `dinput.c`) and kernel-style test drivers (`driver_bus.c`, `driver_hid*.c`), enabling deterministic synthetic HID workflows.

**Risks**
- Macro-heavy style can obscure call sites and complicate debugging.
- Any mismatch between header declarations and driver implementation structures/IOCTL expectations can silently corrupt tests.

**Study notes**
- Keep this open while reading `device8.c`; most “magic” bus/hid helpers resolve here.
- Understand the `*_` suffixed real functions vs convenience macros for line/file-aware assertions.

---

## `sources/gaming/wine/dlls/dinput/tests/driver_bus.c`
**Purpose**
- Native PnP/HID bus test driver implementing synthetic child HID devices and deterministic IOCTL/event sequencing for DirectInput tests.

**Important symbols / configuration**
- Core structures:
  - `wait_queue`, `expect_queue`, `input_queue`, `irp_queue`
  - `device` base + `phys_device` (PDO) + `func_device` (FDO)
- Queue engines:
  - `expect_queue_*` validates incoming HID control traffic against scripted expectations.
  - `input_queue_*` feeds scripted input reports to consumers (including polled mode loop).
- PnP handling:
  - `pdo_pnp()`, `fdo_pnp()`, `driver_pnp()`
  - child PDO lifecycle via `create_child_pdo()`, `append_child_device()`, `remove_child_device()`
- IOCTL dispatch:
  - HID internal I/O on PDO (`IOCTL_HID_*`) in `pdo_internal_ioctl()`
  - external test control (`IOCTL_WINETEST_*`) in `pdo_ioctl()` / `fdo_ioctl()`
- Driver entrypoints:
  - `DriverEntry`, `driver_add_device`, major function table setup.

**Dependencies**
- Kernel/WDM/HID stack (`ntoskrnl`, `wdm`, `hidclass` contracts).
- Wine test-driver support (`winetest_init`, `winetest_cleanup`, assertion macros).
- Shared HID protocol definitions in `driver_hid.h`.

**Integration role**
- This is the low-level simulator that makes high-level tests reproducible: it creates fake HID devices, enforces expected report/control exchanges, and exposes control IOCTLs used by `dinput_test.h` helpers.

**Risks**
- Concurrency complexity (spinlocks, cancel routines, pending IRPs) can introduce race bugs or stuck waits.
- Queue mismatch handling is subtle (`todo_wine`, wine-only/broken expectation flags); incorrect expectation scripts can create misleading failures.
- PnP/remove paths are sensitive; leaked pending IRPs or wrong state transitions can destabilize subsequent tests.

**Study notes**
- Focus first on `expect_queue_next()` and `input_queue_read()/reset()` to understand test determinism.
- Then trace IOCTL path split: `driver_ioctl` -> `fdo_ioctl/pdo_ioctl` and `driver_internal_ioctl` -> `pdo_internal_ioctl`.
- This file is effectively the “hardware simulator + protocol oracle” for the DirectInput test suite.

