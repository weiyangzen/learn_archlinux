# Research: sources/graphics/drm/nouveau/nvif/unpack.h

Source group: `group-020529-2a3bc379b889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/nouveau/nvif/cl0080.h`
### Purpose
Defines the `NV_DEVICE` class (`0x80`, referenced from `class.h`) request/response payloads for basic device identity/info/time queries.

### Important symbols/config
- `struct nv_device_v0`: constructor-style payload with `device` selector (`~0` means default client device).
- Method IDs:
  - `NV_DEVICE_V0_INFO` (`0x00`)
  - `NV_DEVICE_V0_TIME` (`0x01`)
- `struct nv_device_info_v0`:
  - Bus/platform enums (`IGP/PCI/AGP/PCIE/SOC`)
  - GPU family enums (`TNT` through `MAXWELL`)
  - Hardware identity fields: `chipset`, `revision`, textual `chip` and `name`
  - Memory sizing: `ram_size`, `ram_user`
- `struct nv_device_time_v0`: returns `time` (64-bit).

### Dependencies
- Linux fixed-width types (`__u8`, `__u16`, `__u64`).
- Coupled to `NV_DEVICE` class ID in `nvif/class.h`.

### Integration role
Used as class-specific method payloads under NVIF method IOCTL flow (`ioctl.h` + `NVIF_IOCTL_V0_MTHD`), giving user/client-side code a stable way to interrogate GPU identity/capacity.

### Risks
- Versioned struct evolution: callers must negotiate `version` correctly.
- Platform/family enums are finite; newer architectures may require extension.
- String fields are fixed-size; truncation handling must be consistent.

### Study notes
Track where `NV_DEVICE_V0_INFO/TIME` are dispatched in nvif object method handlers to map raw hardware register provenance (`NV_PMC_BOOT_0`) to exposed fields.

---

## `sources/graphics/drm/nouveau/nvif/cl9097.h`
### Purpose
Defines ZBC (zero-bandwidth clear) method payloads for Fermi/Kepler/Maxwell 3D classes (`FERMI_A/B/C`, `KEPLER_*`, `MAXWELL_*` in `class.h`).

### Important symbols/config
- Method IDs:
  - `FERMI_A_ZBC_COLOR` (`0x00`)
  - `FERMI_A_ZBC_DEPTH` (`0x01`)
- `struct fermi_a_zbc_color_v0`:
  - Rich `format` enum set (float/int/packed formats)
  - `index` slot selector
  - `ds[4]` and `l2[4]` values (likely distinct hardware representations/caches)
- `struct fermi_a_zbc_depth_v0`:
  - Depth format enum currently `FP32`
  - `index`, `ds`, `l2`.

### Dependencies
- Class IDs in `nvif/class.h` determine which engines accept these method payloads.
- NVIF method transport from `ioctl.h`.

### Integration role
Provides per-class method argument ABI for programming clear-color/depth tables used by graphics engines.

### Risks
- Format enum mismatch with hardware generation can cause invalid programming.
- Index bounds are not encoded here; validation must occur in implementation.
- ABI is v0-only in this snippet; extension path depends on versioning discipline.

### Study notes
Correlate `format` codes with hardware method docs/driver tables to confirm DS vs L2 encoding semantics and per-generation support masks.

---

## `sources/graphics/drm/nouveau/nvif/class.h`
### Purpose
Central class-ID registry for NVIF object creation and method routing, mixing synthetic NVIF control classes and NVIDIA-assigned hardware/software classes.

### Important symbols/config
- Synthetic (negative) NVIF-only classes:
  - `NVIF_CLASS_CONTROL`, `PERFMON`, `PERFDOM`, `SW_*`
- Hardware/firmware class IDs:
  - Core: `NV_DEVICE`, DMA classes, channel classes (`*_CHANNEL_DMA`, `*_GPFIFO`)
  - Display pipeline classes (`*_DISP*`, cursor/overlay/core/base channels)
  - 3D/compute/copy/decode/security engines (`FERMI_A`, `KEPLER_*`, `MAXWELL_*`, `*_MSVLD`, `*_MSPDEC`, `*_COMPUTE_*`, etc.)

### Dependencies
- Each comment maps ID to corresponding `cl*.h`/`if*.h` payload header.
- Consumed by `nvif_ioctl_new_v0.oclass` and method paths (`ioctl.h`).

### Integration role
Acts as the canonical lookup between numeric class IDs and class-specific ABI headers for object instantiation and operation.

### Risks
- Misaligned class ID ↔ payload struct usage leads to hard-to-debug ioctl failures.
- Synthetic negative classes require careful signed handling (`__s32 oclass` is correct in `ioctl_new_v0`).
- Large matrix of generation-specific IDs increases maintenance error risk.

### Study notes
Build a cross-reference table: class ID → header → supported methods/events; this is key for tracing object lifecycles during nvif ioctl debugging.

---

## `sources/graphics/drm/nouveau/nvif/if0002.h`
### Purpose
Defines `NVIF_CLASS_PERFMON` query method payloads for discovering performance monitoring domains/signals/sources.

### Important symbols/config
- Query method IDs:
  - `NVIF_PERFMON_V0_QUERY_DOMAIN`
  - `..._QUERY_SIGNAL`
  - `..._QUERY_SOURCE`
- Returned metadata structs:
  - `nvif_perfmon_query_domain_v0`: domain ID, counter count, signal count, name
  - `nvif_perfmon_query_signal_v0`: domain-scoped signal, source count, name
  - `nvif_perfmon_query_source_v0`: domain+signal source entry with `source`, `mask`, name

### Dependencies
- Tied to synthetic class `NVIF_CLASS_PERFMON` (`class.h`).
- Used via NVIF method ioctl (`nvif_ioctl_mthd_v0`).

### Integration role
Discovery layer used before configuring actual counters (feeds `if0003.h` perf domain configuration).

### Risks
- Iteration fields (`iter`) imply paginated enumeration; caller logic must handle continuation correctly.
- Fixed name buffers may truncate labels.
- Domain/signal/source validity depends on chipset and firmware.

### Study notes
Trace how `iter` is advanced/reset in caller code; enumeration contract correctness is crucial for tools consuming perfmon metadata.

---

## `sources/graphics/drm/nouveau/nvif/if0003.h`
### Purpose
Defines `NVIF_CLASS_PERFDOM` configuration and sampling/readout ABI for performance counter domains.

### Important symbols/config
- `struct nvif_perfdom_v0`:
  - `domain`, `mode`
  - Four counters (`ctr[4]`), each with:
    - `signal[4]`
    - `source[4][8]` bitmasks/selectors
    - `logic_op`
- Method IDs:
  - `NVIF_PERFDOM_V0_INIT`
  - `NVIF_PERFDOM_V0_SAMPLE`
  - `NVIF_PERFDOM_V0_READ`
- `struct nvif_perfdom_read_v0`: returns `ctr[4]` values and `clk`.

### Dependencies
- Class ID `NVIF_CLASS_PERFDOM` from `class.h`.
- Signal/source domain vocabulary discovered through `if0002.h`.

### Integration role
Runtime perf counter programming/readback path: enumerate via perfmon (`if0002`), configure perfdom (`if0003`), then sample/read.

### Risks
- Dense nested arrays make indexing mistakes likely.
- ABI exposes only four counters here; overflow/scaling behavior is implementation-dependent.
- `logic_op` semantics are not documented in this header; misuse can invalidate measurements.

### Study notes
Document per-field semantics from implementation sites before building tools; especially `mode`, `logic_op`, and source matrix interpretation.

---

## `sources/graphics/drm/nouveau/nvif/ioctl.h`
### Purpose
Defines core NVIF ioctl envelope and per-operation payload structs for object lifecycle, MMIO access, mapping, methods, and notifications.

### Important symbols/config
- `NVIF_VERSION_LATEST = 0` convention.
- `struct nvif_ioctl_v0` envelope:
  - `type` enum: `NOP`, `SCLASS`, `NEW`, `DEL`, `MTHD`, `RD`, `WR`, `MAP`, `UNMAP`, `NTFY_*`
  - ownership/routing controls (`owner`, `route`)
  - `token`, `object`, flexible `data[]`
- Key operation payloads:
  - `nvif_ioctl_sclass_v0`: query supported classes and version ranges
  - `nvif_ioctl_new_v0`: create object (`handle`, `oclass`, class-specific `data[]`)
  - `nvif_ioctl_mthd_v0`: invoke class method (`method`, method `data[]`)
  - `nvif_ioctl_rd_v0` / `wr_v0`: sized register read/write by address
  - `map_v0` / `unmap`
  - `ntfy_new/del/get/put` for event channel management

### Dependencies
- Class IDs and class payloads (`class.h`, `cl*.h`, `if*.h`).
- Event payloads (comment references `event.h`).
- Kernel errno behavior and object routing rules in nvif core.

### Integration role
Primary transport ABI between nvif clients and nouveau backend; all class-specific interfaces are tunneled through this envelope.

### Risks
- Flexible-array payloads require strict size/version validation.
- Route/owner misuse can expose wrong object scope.
- RD/WR operations are high-risk if address/size validation is weak.
- Notification index lifecycle bugs can leak or race.

### Study notes
Map each `type` to handler path and expected `data[]` schema; this is the central debugging axis for nvif failures.

---

## `sources/graphics/drm/nouveau/nvif/unpack.h`
### Purpose
Provides helper macros for backward-compatible unpack/version handling of nvif method payloads.

### Important symbols/config
- `nvif_unvers(r,d,s,m)`:
  - Treats `-ENOSYS` with exact `sizeof(m)` as acceptable “no-op version” case.
  - Nulls data and zeroes size.
- `nvif_unpack(r,d,s,m,vl,vh,x)`:
  - On `-ENOSYS` and sufficient size + version range, consumes header `m`,
  - Advances pointer/remaining size,
  - Evaluates predicate `x`,
  - Returns `-E2BIG` if trailing bytes remain unexpectedly.

### Dependencies
- Linux errno values (`-ENOSYS`, `-E2BIG`).
- Callers using `void **data` + size state machine for payload parsing.

### Integration role
Common parsing idiom to accept multiple ABI versions while preventing unnoticed extra/truncated payload data.

### Risks
- Macro side effects and expression evaluation order can surprise callers.
- Uses assignment inside condition (`if (_ret = 0, !(x))`); intentional but easy to misread.
- Pointer arithmetic assumes byte-addressable valid buffer and correct initial size.

### Study notes
When auditing call sites, check that arguments are side-effect free and that `x` fully validates consumed payload semantics, not just structural size/version.

