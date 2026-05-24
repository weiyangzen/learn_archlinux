# Research: sources/gaming/wine/dlls/dinput/tests/psh_hid_macros.h

Source group: `group-018744-769e3d6f9b6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dinput/tests/hotplug.c`

- **Purpose**: End-to-end hotplug regression tests for Wine `dinput`, covering DirectInput device loss/reacquire behavior, Win32 device notifications (`WM_DEVICECHANGE` / `RegisterDeviceNotification`), cfgmgr32 CM notifications, and WinRT Windows.Gaming.Input custom-controller flows.
- **Important symbols/configuration**:
  - `DIRECTINPUT_VERSION 0x0800` plus explicit testing of versions `0x500`, `0x700`, `0x800` via `test_input_lost()`.
  - COM/WinRT dynamic imports: `RoGetActivationFactory`, `RoInitialize`, `WindowsCreateString`, `WindowsDeleteString` loaded by `load_combase_functions()`.
  - Event/message pump helper: `msg_wait_for_events_()` wraps `MsgWaitForMultipleObjects` + message dispatch.
  - HID simulation descriptor built with `psh_hid_macros.h`/`pop_hid_macros.h`; uses Wine test bus helpers (`hid_device_start/stop`, `dinput_test_device_thread`, `sync_ioctl`).
  - Notification validation state is global (`device_change_*`, `handle_devnotify`, `handle_cmnotify`) and consumed by `devnotify_wndproc` and `cm_notify_callback`.
  - WinRT custom controller plumbing: `controller_handler`, `custom_controller` (`IGameControllerImpl` + sink interfaces), `custom_factory` (`ICustomGameControllerFactory`).
- **Dependencies**:
  - Win32: window classes, message loop, events/semaphores/threads, device broadcast structs.
  - DirectInput APIs and Wine test helpers from `dinput_test.h`.
  - cfgmgr32 notification APIs (`CM_Register_Notification`) with local stubs when unavailable.
  - WinRT Windows.Gaming.Input interfaces (`windows.gaming.input.custom.h`, `windows.foundation.h`).
- **Integration role**:
  - Verifies that simulated HID hotplug events propagate consistently across three layers: DirectInput, Win32 notification system, and WinRT controller abstraction.
  - Guards behavior contracts such as `DIERR_INPUTLOST`/`DIERR_UNPLUGGED`, stable `guidInstance` across replug, notification payload layout, and custom factory callback ordering.
- **Risks / fragile areas**:
  - Timing-sensitive async behavior (threads, event waits, message pump) can cause flaky failures.
  - Heavy reliance on global mutable expectation counters makes callback ordering assumptions strict.
  - Platform divergence already acknowledged with `todo_wine` / `broken(...)`; expected-result drift is possible across Windows versions/architectures.
  - Partial fallback stubs for cfgmgr32 may reduce realism when the DLL is absent.
- **Study notes**:
  - Read in order: `test_input_lost()` -> `test_RegisterDeviceNotification()` -> `test_windows_gaming_input()` to see increasing stack depth.
  - Track state transitions around unplug/replug: acquired -> input lost -> unplugged -> reacquire.
  - For WinRT flow, focus on callback sequence: raw added event, factory create/init, input resumed/suspended, removal events.

## `sources/gaming/wine/dlls/dinput/tests/pop_hid_macros.h`

- **Purpose**: Cleanup header that undefines all HID report-construction macros previously introduced by `psh_hid_macros.h`.
- **Important symbols/configuration**:
  - `#undef` list covers item encoders (`SHORT_ITEM_*`, `LONG_ITEM`) and semantic HID tokens (`USAGE_*`, `INPUT`, `COLLECTION`, flags like `Var`, `Abs`, etc.).
- **Dependencies**:
  - Paired with `psh_hid_macros.h`; assumes macros are currently defined in translation unit.
- **Integration role**:
  - Prevents macro namespace leakage after inline HID descriptor blocks, keeping later code safe from accidental macro collisions.
- **Risks**:
  - If included without prior `psh_hid_macros.h`, harmless but redundant.
  - Missing an `#undef` for newly added macro names would reintroduce contamination risk.
- **Study notes**:
  - Treat as “macro scope close”; always verify push/pop pairing around descriptor literals.

## `sources/gaming/wine/dlls/dinput/tests/psh_hid_macros.h`

- **Purpose**: Defines compact preprocessor helpers for writing raw HID report descriptors as byte arrays in tests.
- **Important symbols/configuration**:
  - Flag/value constants for HID main/global/local item bits (`Data`, `Var`, `Rel`, etc.) and collection kinds (`Application`, `Physical`, ...).
  - Byte encoders: `SHORT_ITEM_0/1/2/4`, `LONG_ITEM`.
  - High-level item builders: `INPUT`, `OUTPUT`, `FEATURE`, `COLLECTION`, `USAGE_PAGE`, `REPORT_SIZE`, `USAGE_MINIMUM`, etc.
  - Includes `<hidusage.h>` for usage-page/usage IDs.
- **Dependencies**:
  - HID specification item encoding semantics.
  - Companion `pop_hid_macros.h` to undefine macros after use.
- **Integration role**:
  - Makes HID descriptors in tests readable and maintainable while still producing exact byte sequences expected by low-level HID paths.
- **Risks**:
  - Macro misuse can silently emit malformed descriptors (wrong `n` width or signedness assumptions).
  - Global macro names are generic; forgetting the matching pop header can break unrelated code.
- **Study notes**:
  - Map each helper to HID item format: `(tag,type,size)` packing explains emitted bytes.
  - When debugging descriptor issues, expand macros mentally or with preprocessor output to verify exact byte stream.

