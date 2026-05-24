# Research: sources/graphics/drm/tests/proptest/meson.build

Source group: `group-020540-1be223f1cd81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/tests/proptest/Android.bp`
**Purpose**
Defines Android Soong build for the `proptest` test binary.

**Important symbols/config**
- `cc_binary { name: "proptest" }`: produces executable.
- `defaults: ["libdrm_defaults"]`: inherits common libdrm compile/link settings.
- `srcs: ["proptest.c"]`: single-source tool.
- `shared_libs: ["libdrm"]`, `static_libs: ["libdrm_util"]`: links DRM userspace API plus test/util helpers.

**Dependencies**
- Build-time: Soong module `libdrm_defaults`.
- Link-time: `libdrm`, `libdrm_util`.

**Integration role**
Android-side build entry for this DRM property test utility; keeps it aligned with libdrm test infrastructure.

**Risks**
- If `libdrm_defaults` or `libdrm_util` diverge from non-Android build equivalents, behavior/build flags may differ across platforms.

**Study notes**
- Compare with Meson link targets (`libutil` vs `libdrm_util`) when tracking cross-build inconsistencies.

---

### `sources/graphics/drm/tests/proptest/meson.build`
**Purpose**
Defines Meson build/install behavior for the same `proptest` executable.

**Important symbols/config**
- `executable('proptest', files('proptest.c'), ...)`.
- `c_args : libdrm_c_args`.
- `include_directories : [inc_root, inc_tests, inc_drm]`.
- `link_with : [libdrm, libutil]`.
- `install : with_install_tests` gates install by test-install option.

**Dependencies**
- Meson variables from parent project: `libdrm_c_args`, include dirs, `libdrm`, `libutil`, `with_install_tests`.

**Integration role**
Primary non-Android build wiring for the test binary in libdrm’s test suite.

**Risks**
- Dependency naming mismatch with Android (`libutil` vs `libdrm_util`) can hide platform-specific link/runtime differences.

**Study notes**
- `with_install_tests` suggests this tool is intended for optional deployed test environments, not core runtime.

---

### `sources/graphics/drm/tests/proptest/proptest.c`
**Purpose**
CLI utility to inspect and set KMS object properties (connectors/CRTCs) via libdrm.

**Important symbols/config**
- Globals: `int fd; drmModeResPtr res`.
- `U642I64(uint64_t)`: reinterpret helper for signed-range property limits.
- Read path:
  - `listAllProperties()` -> `listConnectorProperties()` + `listCrtcProperties()`.
  - `listObjectProperties()` uses `drmModeObjectGetProperties`.
  - `dump_prop()` prints metadata/flags/types/current value; `dump_blob()` hex-dumps blob payloads.
- Write path:
  - `setProperty(argv)` expects `[obj id] [obj type] [prop id] [value]`.
  - Supports object types: `connector`, `crtc`.
  - Calls `drmModeObjectSetProperty`.
- CLI options: `-D DEVICE`, `-M MODULE` passed to `util_open(device, module)`.

**Dependencies**
- libdrm headers/APIs: `xf86drm.h`, `xf86drmMode.h`.
- local test utils: `util/common.h`, `util/kms.h` (`util_open`).
- kernel DRM/KMS object model availability at runtime.

**Integration role**
Diagnostic/mutation tool inside DRM tests, useful for validating driver property exposure and manual property writes.

**Risks**
- Minimal input validation: `atoi/atoll` accept malformed input silently.
- Narrow object-type support (no plane/property objects), limiting modern atomic-KMS workflows.
- `U642I64` uses pointer punning; can violate strict-aliasing rules.
- Signed value printing path uses `uint64_t value` with signed format in one branch, which is type-fragile.
- Property writes are immediate and unchecked for policy/safety beyond kernel return code.

**Study notes**
- “Copied from modetest” comment indicates shared logic lineage; cross-check with `modetest` for newer property-type handling.
- Good quick map of DRM property taxonomy: range, signed range, enum, bitmask, blob, object flags.

