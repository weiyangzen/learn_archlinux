# Research: sources/gaming/wine/dlls/cfgmgr32/tests/Makefile.in

Source group: `group-018511-186f50868e8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cfgmgr32/tests/Makefile.in`

**Purpose**
- Defines the Wine test module for `cfgmgr32` and its compilation inputs.

**Important symbols/configuration**
- `TESTDLL = cfgmgr32.dll`: binds this test to the `cfgmgr32` DLL test target.
- `IMPORTS = cfgmgr32 user32 setupapi ole32 uuid advapi32`: explicit runtime/import dependencies for test linking.
- `SOURCES = cfgmgr32.c`: single test source file.

**Dependencies**
- Core config-manager API (`cfgmgr32`) plus SetupAPI, registry/security/system support libs needed by device/class/property tests.

**Integration role**
- Build-system glue that registers and links this test into Wine’s test harness.

**Risks**
- Missing/incorrect import list can cause unresolved symbols at link/runtime.
- Tight coupling to Windows-style API surface means import changes in upstream Wine can break test build.

**Study notes**
- This file is minimal; most behavior and compatibility intent is in `cfgmgr32.c`.

---

## `sources/gaming/wine/dlls/cfgmgr32/tests/cfgmgr32.c`

**Purpose**
- Comprehensive conformance test suite for `cfgmgr32` and newer DevQuery APIs, validating Wine behavior vs Windows across success paths, invalid-arg handling, edge cases, and data formatting/casing.

**Important symbols/configuration**
- Helper/assert infrastructure:
- `debugstr_ok`, `ok_wcs`, `ok_str`, `ok_u4`, `ok_x4`, `ok_ptr` for readable assertions.
- `guid_string`, `compare_unicode_string`, `check_object_name_` for GUID/object-name verification.
- Dynamic API pointers loaded from `cfgmgr32.dll`:
- `pDevCreateObjectQuery`, `pDevGetObjects`, `pDevGetObjectProperties`, `pDevFindProperty`, etc.
- `next_devinst` is a test-side tracker used across devnode-location tests.
- `DEFINE_DEVPROPKEY(...)` entries (e.g., `DEVPROPKEY_GPU_LUID`, `DEVPKEY_dummy`) are used to probe property behavior, including nonexistent-property semantics (`DEVPROP_TYPE_EMPTY`).

**Dependencies**
- Heavy Win32/WDM surface: `setupapi`, `cfgmgr32`, `devpkey`, `devquery`, registry APIs, NT object query APIs.
- Uses real machine device state (HID/display interfaces, registry class/device keys), so results depend on host environment.

**Integration role**
- Regression net for Wine’s `cfgmgr32` implementation:
- Legacy CM APIs (`CM_Locate_DevNode`, class/devnode registry/property APIs, ID/interface list APIs).
- Notification APIs (`CM_Register_Notification`/unregister).
- Newer object-query APIs (`DevGetObjects`, `DevCreateObjectQuery`, property filters/logical operators).
- Cross-checks many `cfgmgr32` results against SetupAPI to enforce parity.

**Risks**
- Environment sensitivity: tests may skip/fail depending on available HID/display devices, locale, permissions, and registry layout.
- `todo_wine`, `broken`, `flaky_wine` markers indicate known divergences/unstable expectations; these are intentional but can hide regressions if overused.
- Casing/canonicalization expectations (upper/lower segments in IDs/paths) are strict and easy to regress.
- Some tests create/delete registry keys when allowed; failure cleanup paths matter.

**Study notes**
- Read by functional clusters:
1. Error-code mapping (`CM_MapCrToWin32Err`).
2. Device/interface enumeration and ID/path casing.
3. Class key/property/registry APIs.
4. Devnode key/property/registry APIs.
5. DevQuery object/property/filter logic (including boolean expression parser behavior).
- `START_TEST(cfgmgr32)` order is meaningful for understanding shared state assumptions (`next_devinst`) and progressive coverage.


