# Research: sources/desktop/mutter/src/tests/drm-mock/meson.build

Source group: `group-011671-1bedd976bad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/drm-mock/drm-mock.c`

**Purpose**
- Implements a test-time DRM shim library that intercepts selected `libdrm` calls.
- Supports two behaviors:
  - deterministic error injection per call type;
  - post-call resource filtering for connector objects.

**Important symbols / configuration**
- `queued_errors[DRM_MOCK_N_CALLS]`: per-call FIFO queue of errno values to inject.
- `resource_filters[DRM_MOCK_N_CALL_FILTERS]`: per-filter hook storage (`filter_func` + `user_data`).
- `maybe_mock_error(DrmMockCall)`: pops one queued error, sets `errno`, returns `-errno`.
- `MOCK_FUNCTION(...)` macro: generates wrappers that:
  1. lazily resolve real symbol via `dlsym(RTLD_NEXT, "...")`,
  2. apply queued error injection,
  3. otherwise forward to real function.
- `MOCK_FILTER_FUNCTION(...)` macro: wraps real function and applies resource filter callback on returned resource.
- Wrapped DRM APIs:
  - `drmModeAtomicCommit`
  - `drmModePageFlip`
  - `drmModeSetCrtc`
  - `drmModeGetConnector` (filter hook only)
- Public controls:
  - `drm_mock_queue_error`
  - `drm_mock_set_resource_filter`
  - `drm_mock_unset_resource_filter`

**Dependencies**
- GLib (`GList`, `g_return_if_fail`, atomics, alloc helpers, `g_autofree`).
- `dlfcn.h` (`dlsym`, `RTLD_NEXT`) for symbol interposition.
- `libdrm` types and ABI via header inclusion chain.

**Integration role**
- Acts as a shared-object interposer for test runs, likely loaded before/alongside normal DRM path so Mutter tests can force specific kernel/driver failure paths and mutate returned connector resources without real hardware behavior changes.

**Risks**
- No `dlsym` failure checks: null `real_function` would crash on call.
- `queued_errors` operations are not synchronized; concurrent test access can race.
- `drm_mock_set_resource_filter` / `unset` use atomic pointer set, but callback invocation reads pointer non-atomically and does not guard lifetime beyond simple replace.
- Error queue appends arbitrary ints; invalid errno values are not validated.
- Global static state can leak across tests if not reset by harness.

**Study notes**
- Error injection is one-shot per queued entry and FIFO by call type.
- Injection path mirrors libc/libdrm convention: returns negative errno and sets `errno`.
- Filter callback runs *after* real `drmModeGetConnector`, so it can inspect/modify returned struct but not prevent the real call.

---

## `sources/desktop/mutter/src/tests/drm-mock/drm-mock.h`

**Purpose**
- Public interface for the DRM mock interposer used by tests.

**Important symbols / configuration**
- `DRM_MOCK_EXPORT`: default-visibility `extern` for symbols that must remain visible from the shared library.
- `DrmMockCall` enum:
  - `DRM_MOCK_CALL_ATOMIC_COMMIT`
  - `DRM_MOCK_CALL_PAGE_FLIP`
  - `DRM_MOCK_CALL_SET_CRTC`
- `DrmMockCallFilter` enum:
  - `DRM_MOCK_CALL_FILTER_GET_CONNECTOR`
- `DrmMockResourceFilterFunc(gpointer resource, gpointer user_data)`: generic callback for resource mutation/inspection.
- Exported APIs:
  - `drm_mock_queue_error`
  - `drm_mock_set_resource_filter`
  - `drm_mock_unset_resource_filter`

**Dependencies**
- GLib base types (`gpointer`).
- `xf86drmMode.h` for DRM mode-setting types used by consumers and ABI compatibility expectations.

**Integration role**
- Defines the stable control surface used by test code to configure the runtime behavior of the interposer library.

**Risks**
- Type-erased callback argument (`gpointer resource`) relies on callers knowing exact resource type per filter enum.
- No API for clearing queued errors globally or querying state; harness discipline is required.

**Study notes**
- Enum sentinel values (`DRM_MOCK_N_CALLS`, `DRM_MOCK_N_CALL_FILTERS`) directly size global arrays in implementation; adding new call types requires synchronized enum+wrapper updates.

---

## `sources/desktop/mutter/src/tests/drm-mock/meson.build`

**Purpose**
- Build definition for the `drm-mock` test shared library and a dependency object for linking in test targets.

**Important symbols / configuration**
- `shared_library('drm-mock', ...)`:
  - source: `drm-mock.c`
  - deps: `glib_dep`, `libdrm_dep`
  - `install: false` (test-only artifact)
- `drm_mock_dep = declare_dependency(link_with: drm_mock)`

**Dependencies**
- Meson variables expected from parent build (`glib_dep`, `libdrm_dep`).
- Shared-library linking needed for dynamic symbol interposition behavior.

**Integration role**
- Produces the `.so` consumed by test binaries/harness; `drm_mock_dep` simplifies attaching the mock library during test target setup.

**Risks**
- If tests rely on runtime interposition, build/link alone is insufficient; harness must load library in correct order/environment.
- No explicit version script/export map here; symbol visibility relies on `DRM_MOCK_EXPORT` and compiler defaults.

**Study notes**
- `install: false` confirms this is internal to test infrastructure, not runtime product code.

