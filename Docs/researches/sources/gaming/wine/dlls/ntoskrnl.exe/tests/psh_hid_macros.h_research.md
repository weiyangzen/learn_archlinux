# Research: sources/gaming/wine/dlls/ntoskrnl.exe/tests/psh_hid_macros.h

Source group: `group-019271-9bc34224649c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ntoskrnl.exe/tests/ntoskrnl.c`
- **Purpose:** Main user-mode harness for `ntoskrnl.exe` Wine tests. It stages embedded test drivers, signs/installs/starts them, drives IOCTL-based scenarios, and validates Windows kernel behavior contracts (I/O cancellation, IRP completion, object/file info, PnP, SetupAPI, service control, network path tests).
- **Important symbols/configuration:** `testsign_context` + `testsign_create_cert/testsign_sign` (temporary cert + signing), `load_driver/start_driver/unload_driver`, `cat_okfile()` (collects kernel-side assertions), global shared state (`test_data`, `modified_value`, `device`), large behavior suites (`test_overlapped`, `test_return_status`, `test_object_info`, `test_pnp_driver`, `test_pnp_devices`), optional APIs resolved dynamically (`CancelIoEx`, `SetFileCompletionNotificationModes`, `DevCreateObjectQuery`).
- **Dependencies:** Heavy Win32/NT stack: SCM (`winsvc`), NT native APIs (`Nt*`), Crypto/Cert/Catalog (`wincrypt`, `mssign`, `mscat`, `mssip`), SetupAPI/CfgMgr32/NewDev for PnP install/enumeration, Winsock for netio driver test, plus test driver resources (`driver.dll`, `driver2.dll`, `driver3.dll`, `driver_netio.dll`, `driver_pnp.dll`) and IOCTL/contracts from `driver.h`.
- **Integration role:** Orchestrator that bridges user-mode Wine test framework and kernel-mode driver test payloads. It coordinates shared-memory counters (`Global\winetest_ntoskrnl_section`) and log relay file (`C:\windows\winetest_ntoskrnl_okfile`) used by kernel test helpers.
- **Risks/fragility:** Requires elevated privileges and mutates machine state (local-machine cert stores, service DB, driver install). Many OS-version branches (`todo_wine`, `broken`) indicate expected behavioral drift; async/cancellation tests are race-sensitive. Secure Boot/signing policy can skip/fail driver start. Cleanup robustness is critical to avoid leftover services/INF/catalog artifacts.
- **Study notes:** Read this together with `driver.h` and corresponding driver source to map each `IOCTL_WINETEST_*` to kernel behavior. Focus first on `test_overlapped()` and `do_return_status()` for semantics, then `test_pnp_driver()/test_pnp_devices()` for end-to-end setup/install/enumeration lifecycle.

### `sources/gaming/wine/dlls/ntoskrnl.exe/tests/pop_hid_macros.h`
- **Purpose:** “Pop” hygiene header that undefines HID descriptor helper macros after use.
- **Important symbols/configuration:** Massive `#undef` list for item builders (`INPUT`, `USAGE_PAGE`, etc.) and bit flags (`Data`, `Var`, `Rel`, ...).
- **Dependencies:** Preprocessor-only; no runtime linkage.
- **Integration role:** Paired include with `psh_hid_macros.h` to create temporary macro DSL scopes when constructing HID report descriptors in tests.
- **Risks/fragility:** Namespace cleanup depends on exact macro-name matching; this file undefines `Array` while push header defines `Ary`, so `Ary` can leak if not undefined elsewhere.
- **Study notes:** Verify include pairing patterns (`psh_*` then descriptor definitions then `pop_*`) across HID-related tests.

### `sources/gaming/wine/dlls/ntoskrnl.exe/tests/psh_hid_macros.h`
- **Purpose:** “Push” header that defines a compact macro DSL for HID report descriptor byte encoding.
- **Important symbols/configuration:** Bitfield flags (`Data/Cnst`, `Var`, `Rel`, etc.), collection kinds (`Physical`, `Application`, ...), short-item encoders (`SHORT_ITEM_0/1/2/4`, `LONG_ITEM`), and concrete HID item macros (`INPUT`, `REPORT_SIZE`, `USAGE_MINIMUM`, etc.).
- **Dependencies:** `#include <hidusage.h>` and C preprocessor expansion.
- **Integration role:** Lets tests declare HID descriptors declaratively instead of hand-writing raw byte literals; improves readability and consistency of HID test vectors.
- **Risks/fragility:** Macro-only interface has no type safety; truncation/sign issues can be hidden in macro expansion. Naming mismatch with pop header (`Ary` vs `Array`) can leave macro pollution.
- **Study notes:** Expand one descriptor with preprocessor output to confirm emitted bytes match HID spec expectations.

### `sources/gaming/wine/dlls/ntoskrnl.exe/tests/utils.h`
- **Purpose:** Kernel-side Wine test shim used by test drivers to emit assertions/logging and aggregate pass/fail counters back to the user-mode harness.
- **Important symbols/configuration:** Global winetest counters, `winetest_get_thread_data()` TLS-like pool, `winetest_vprintf()` -> `ZwWriteFile(okfile, ...)`, `winetest_init()` (maps `\BaseNamedObjects\winetest_ntoskrnl_section`, opens `\??\C:\windows\winetest_ntoskrnl_okfile`), `winetest_cleanup()` (atomic counter merge back to shared section).
- **Dependencies:** NT kernel/DDK (`wdm.h`, `Ke*`, `Zw*`, `PsGetCurrentThreadId`) plus `wine/test.h` structures (`test_data`, thread-data layout).
- **Integration role:** Shared infrastructure consumed by kernel driver test binaries so they behave like normal Wine tests while running in kernel context.
- **Risks/fragility:** Fixed-size thread data pool (`128`) with index logic that can go out-of-bounds if thread cardinality exceeds capacity; print locking stubs are no-ops; timing API is stubbed (`winetest_get_time()` returns `0`), limiting timing diagnostics.
- **Study notes:** Validate how `struct winetest_thread_data` is defined in `wine/test.h`, and audit driver test thread counts to confirm pool-capacity assumptions.

