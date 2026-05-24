# Research: sources/virtualization-containers/libvirt/tests/schemas/cpu-baseline.rng.in

Source group: `group-029822-53136911ec82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/schemas/cpu-baseline.rng.in`

- **Purpose**
  - RELAX NG test schema for CPU-related XML fixtures used by libvirt tests (baseline/compare style CPU data inputs).
- **Important symbols/configuration**
  - `start -> cputestdata`
  - `cputestdata` allows one of: `guestcpu`, `hostcpu`, `cpuTest`, `cpudata`.
  - `cputest` defines `<cpuTest>` containing one-or-more `guestcpu|hostcpu`.
  - `cpudata` defines `<cpudata arch="x86">` with:
    - one-or-more `<cpuid ...>` entries (`eax_in/ecx_in/eax/ebx/ecx/edx` as `hexuint`)
    - zero-or-more `<msr ...>` entries (`index/eax/edx` as `hexuint`)
  - `arch` choice is currently restricted to `x86` only.
- **Dependencies**
  - Includes `@SCHEMADIR@/basictypes.rng` (for `hexuint` etc.).
  - Includes `@SCHEMADIR@/cputypes.rng` (for `guestcpu`, `hostcpu` definitions).
- **Integration role**
  - Validates CPU test input documents against production schema fragments, ensuring test XML shape matches parser expectations.
- **Risks**
  - Hard-coded `x86` limits reuse for non-x86 test data.
  - Tight attribute requirements on `cpuid`/`msr` can break many fixtures if upstream format evolves.
- **Study notes**
  - `interleave` means `cpuid` and `msr` element ordering is flexible.
  - Useful file to inspect when CPU test fixtures fail schema validation.

---

### `sources/virtualization-containers/libvirt/tests/schemas/device.rng.in`

- **Purpose**
  - Test schema entrypoint for validating a **single** device XML snippet (not full domain XML).
- **Important symbols/configuration**
  - Extends `diskTarget` via `combine="choice"` to allow optional empty `<target/>` in disk definitions (test-only relaxation).
  - `start` is a `choice` over many device types: `disk`, `controller`, `filesystem`, `interface`, `hostdev`, `video`, `tpm`, `vsock`, etc.
- **Dependencies**
  - Includes local `privatedata.rng` (test-private extensions).
  - Includes `@SCHEMADIR@/domainoverrides.rng` (core device/type definitions).
- **Integration role**
  - Acts as a focused validator for per-device XML fixtures in test suites, while piggybacking on main schema definitions.
- **Risks**
  - Large `start` choice must track upstream device taxonomy; omissions cause false test failures.
  - Test-specific `diskTarget` relaxation may diverge from production constraints if overused.
- **Study notes**
  - `combine="choice"` is key: this file augments, not replaces, base pattern definitions from included schemas.

---

### `sources/virtualization-containers/libvirt/tests/schemas/meson.build`

- **Purpose**
  - Build-time generation of test schemas from `.rng.in` templates by substituting schema path variables.
- **Important symbols/configuration**
  - `virschematest_test_schemas_conf` sets `SCHEMADIR` to:
    - `meson.project_source_root() / 'src' / 'conf' / 'schemas'`
  - `virschematest_schemas` list:
    - `cpu-baseline.rng.in`
    - `device.rng.in`
    - `privatedata.rng.in`
  - `configure_file(... output: '@BASENAME@' ...)` emits `.rng` files without `.in`.
- **Dependencies**
  - Meson build system and source-tree schema layout under `src/conf/schemas`.
- **Integration role**
  - Connects test schemas to canonical source schema directory, preventing hard-coded absolute paths in committed test files.
- **Risks**
  - Source tree relocation or schema path changes can silently break include resolution.
  - Missing file in `virschematest_schemas` means template won’t be generated for tests.
- **Study notes**
  - This is the control point for adding new test `.rng.in` templates.

---

### `sources/virtualization-containers/libvirt/tests/schemas/privatedata.rng.in`

- **Purpose**
  - Defines test-side `privateData` schema extensions/restrictions for storage sources and disk devices.
- **Important symbols/configuration**
  - `privateDataStorageSource` (`combine="choice"`): optional `<privateData>` with optional sub-blocks:
    - `nodenames` (one-or-more `nodename`)
    - `reservations` (`mgralias` attr)
    - `objects` (optional `TLSx509 alias`)
  - `nodename` requires `type` in `{storage, format}` and `name` attr.
  - `privateDataDeviceDisk` (`combine="choice"`): optional `<privateData><notAllowed/></privateData>` effectively forbids privateData content in that context.
- **Dependencies**
  - No includes; intended to be included by other schemas (notably `device.rng`).
- **Integration role**
  - Supplies override hooks merged into base schema patterns through `combine="choice"`; enables test coverage of internal/private metadata behavior.
- **Risks**
  - `combine` semantics can be subtle; incorrect base pattern names cause no-op overrides.
  - `notAllowed` usage can be misread; it blocks content in targeted context, potentially surprising fixture authors.
- **Study notes**
  - This file is about contextual policy differences, not generic XML structure; verify where each named pattern is referenced upstream.

