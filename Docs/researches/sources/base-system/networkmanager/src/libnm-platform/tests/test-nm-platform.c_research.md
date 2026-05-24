# Research: sources/base-system/networkmanager/src/libnm-platform/tests/test-nm-platform.c

Source group: `group-004048-8c73a2c1aaed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/libnm-platform/tests/meson.build`

**Purpose**
Defines and registers the `test-nm-platform` unit-test executable for `libnm-platform`.

**Important Symbols / Configuration**
- `executable('test-nm-platform', 'test-nm-platform.c', ...)`
- Include paths: `src_inc`, `top_inc`
- External deps: `glib_dep`, `libudev_dep`
- Internal link targets: `libnm_platform`, `libnm_base`, `libnm_udev_aux`, `libnm_log_core`, `libnm_glib_aux`, `libnm_std_aux`, `libc_siphash`
- Test registration:
  - Name: `src/libnm-platform/tests/test-nm-platform`
  - Runner: `test_script`
  - Args: `test_args + [exe.full_path()]`
  - Timeout: `default_test_timeout`

**Dependencies**
- GLib test framework/runtime.
- libudev for platform/device-facing codepaths.
- Multiple internal NM helper/static libs, indicating this test validates cross-library symbol/API consistency rather than isolated logic only.

**Integration Role**
- Hooks this test binary into Meson test orchestration.
- Uses shared test harness (`test_script`, `test_args`) so behavior/flags are centrally controlled.

**Risks**
- Heavy link surface can hide missing dependency boundaries (test passes because broad libs are linked).
- Timeout inherited globally; may be brittle if environment-dependent tests grow.

**Study Notes**
- Good file to inspect when tracing “why a platform symbol is available in tests.”
- The explicit `link_with` list is a map of coupling between `libnm-platform` tests and adjacent internal libraries.

---

### FILE: `sources/base-system/networkmanager/src/libnm-platform/tests/test-nm-platform.c`

**Purpose**
A platform-focused invariant/consistency test suite:
- compile/link symbol smoke checks,
- static ABI/layout assumptions,
- runtime consistency checks for class metadata and VLAN normalization helpers.

**Important Symbols / Configuration**
- Static layout checks:
  - Many `G_STATIC_ASSERT(_nm_alignof(NMPlatformObject) == _nm_alignof(...))`
  - Covers `NMPObject*` and `NMPlatform*` variants.
- Link/symbol-use smoke test:
  - `test_use_symbols()` with function-pointer array referencing netlink and netns APIs.
  - Ends with `assert(G_N_ELEMENTS(SYMBOLS) == NM_PTRARRAY_LEN(SYMBOLS) + 1)`.
- Link-mode bitset integrity:
  - `test_nmp_link_mode_all_advertised_modes_bits()`
  - Verifies sort order, bounds, and exact reconstruction of `_nmp_link_mode_all_advertised_modes` from `_..._bits`.
- Bridge VLAN semantics:
  - `test_nmp_utils_bridge_vlans_normalize()`
  - `test_nmp_utils_bridge_normalized_vlans_equal()`
  - Validates merge rules (contiguous/overlap + matching flags), non-merge on flag differences, equality behavior on empty/non-empty/flag/range changes.
- NMP class table consistency:
  - `test_nmpclass_consistency()`
  - Checks `_nmp_classes` size vs `NMP_OBJECT_TYPE_MAX`, per-class function-pointer consistency contracts, size relationships, unique type names, and link-type mapping constraints.
- Test harness:
  - `nmtst_init(&argc, &argv, TRUE);`
  - `g_test_add_func(...)` registrations
  - `g_test_run()` entrypoint

**Dependencies**
- Internal headers: `nm-netlink`, `nmp-netns`, `nm-platform-utils`, `nmp-object`, logging/test utils.
- GLib test/assert machinery (`g_assert*`, `g_test_add_func`).
- Relies on internal global tables/arrays (`_nmp_classes`, `_nmp_link_mode_all_advertised_modes*`), so it is tightly coupled to implementation internals.

**Integration Role**
- Acts as a guardrail for low-level platform internals that are easy to break during refactors:
  - symbol visibility/linkage,
  - struct alignment assumptions across unions/casts,
  - canonicalization logic for bridge VLAN ranges,
  - object-type metadata coherence.

**Risks**
- White-box coupling to internal globals means legitimate refactors can require synchronized test updates.
- Alignment static asserts can fail on new architectures/compilers if packing/alignment assumptions shift.
- `test_use_symbols` ensures linkability but not behavioral correctness of listed APIs.
- Bitset consistency test hard-fails (`g_error`) on mismatch; useful but brittle if generation logic changes without coordinated expected updates.

**Study Notes**
- Treat this file as a “contract spec” for `libnm-platform` internals.
- The VLAN tests are especially useful for understanding expected normalization/equality semantics before touching bridge VLAN logic.
- `test_nmpclass_consistency` documents implicit invariants for extending `NMPObjectType` or class handlers.

