# Research: sources/virtualization-containers/libvirt/src/cpu/cpu_ppc64_data.h

Source group: `group-029598-ae970cfb7c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/cpu/cpu.c`
- Purpose: Central architecture-dispatch layer for libvirt CPU logic; exposes generic APIs (`virCPUCompare`, `virCPUGetHost`, `virCPUBaseline`, `virCPUUpdate`, data parse/format/check helpers) and forwards to per-arch `cpuArchDriver` callbacks.
- Important symbols/config: `drivers[]` registration order, `cpuGetSubDriver`/`cpuGetSubDriverByName`, widespread `VIR_ERR_NO_SUPPORT` behavior when a callback is missing, `virCPUCompareUnusable` blocker handling, `virCPUExpandFeatures` sort via `g_qsort_with_data`.
- Dependencies: arch drivers (`cpu_x86`, `cpu_ppc64`, `cpu_s390`, `cpu_arm`, `cpu_riscv64`, `cpu_loongarch`), CPU/XML helpers (`virCPUDef*`, `virXML*`), capabilities (`virCapabilitiesGetNodeInfo`), GLib cleanup/autoptr utilities.
- Integration role: Stable façade used by higher layers (domain XML handling, capability probing, migration compatibility checks) while hiding arch-specific implementation differences.
- Risks: Behavior strongly depends on which callbacks each driver implements; silent “success” paths for partially implemented drivers can reduce validation rigor; architecture-name matching is string-sensitive for data parsing.
- Study notes: Track call chains from `virCPUCompareXML` and `virCPUGetHost`; pay attention to relative CPU update rules (`HOST_MODEL`, `MATCH_MINIMUM`, optional features) and fallback policy checks in `virCPUTranslate`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu.h`
- Purpose: Internal CPU subsystem interface and driver ABI.
- Important symbols/config: `virCPUData` union (`x86`, `ppc64`, `arm`), `struct cpuArchDriver` callback table, exported API prototypes used by other libvirt components.
- Dependencies: `datatypes.h`, `virarch.h`, `domain_capabilities.h`, `cpu_conf.h`, arch data headers.
- Integration role: Contract between generic dispatcher (`cpu.c`) and architecture implementations; also defines utility APIs consumed outside CPU backend.
- Risks: ABI-like coupling inside libvirt: adding/changing callback semantics requires coordinated updates across drivers.
- Study notes: Use this as the index when mapping which functions are optional vs required per architecture.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_arm.c`
- Purpose: ARM/AArch64 CPU driver with map-based model/vendor lookup plus limited host probing on AArch64.
- Important symbols/config: `archs[]` includes armv6l/armv7*/aarch64; map types (`virCPUarmMap`, model/vendor/feature structs); `MAX_CPU_FLAGS=32`; conditional host probing via `getauxval`/`elf_aux_info` and `MIDR_EL1`; driver table `cpuDriverArm`.
- Dependencies: `cpu_map` XML map loader, XML parsing helpers, arch-specific auxv/hwcap headers, `cpu.c` driver ABI.
- Integration role: Supports ARM model validation, baseline (simple first-model strategy), host-model update conversion, and host decode where available.
- Risks: Many callbacks intentionally unimplemented (`decode`, `encode`, `getModels`, etc.); compare logic is intentionally minimal for non-host CPU types; hardcoded 32-flag mapping can drift from kernel-exposed capability evolution.
- Study notes: Inspect ARM CPU map files to understand feature/model coverage; check build flags controlling availability of `getHost`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_arm.h`
- Purpose: Declares exported ARM driver instance.
- Important symbols/config: `extern struct cpuArchDriver cpuDriverArm`.
- Dependencies: `cpu.h`.
- Integration role: Allows `cpu.c` to register ARM backend.
- Risks: None beyond linkage/registration consistency.
- Study notes: Minimal header; main behavior is all in `cpu_arm.c`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_arm_data.h`
- Purpose: Defines ARM-specific low-level CPU data container.
- Important symbols/config: `virCPUarmData { vendor_id, pvr, char **features }`, `VIR_CPU_ARM_DATA_INIT`.
- Dependencies: Included through `cpu.h` union.
- Integration role: Internal representation for ARM decode/probe/data-copy paths.
- Risks: `features` is dynamically allocated string vector; lifecycle discipline is required in copy/free helpers.
- Study notes: Pair with `virCPUarmDataClear`, copy/free in `cpu_arm.c`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_loongarch.c`
- Purpose: Initial/stub LoongArch64 driver.
- Important symbols/config: `archs[] = {VIR_ARCH_LOONGARCH64}`, trivial `compare` returns identical, trivial `update` returns 0, many callbacks NULL.
- Dependencies: Generic CPU driver ABI (`cpu.h`), logging.
- Integration role: Enables architecture recognition and basic pass-through behavior while deferring real capability logic.
- Risks: Very limited validation/baseline/encode/decode support; compatibility checks may be overly permissive.
- Study notes: Treat as placeholder backend; downstream behavior depends on generic fallback handling in `cpu.c`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_loongarch.h`
- Purpose: Declares LoongArch driver symbol.
- Important symbols/config: `extern struct cpuArchDriver cpuDriverLoongArch`.
- Dependencies: `cpu.h`.
- Integration role: Registration linkage.
- Risks: None specific.
- Study notes: No extra API surface.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_map.c`
- Purpose: Shared XML CPU-map loader for vendors/features/models and includes.
- Important symbols/config: `cpuMapLoad`, `cpuMapLoadInclude`, `loadData`, `loadIncludes`; resource lookup via `virFileFindResource` in source tree vs installed `PKGDATADIR`.
- Dependencies: XML/XPath utilities, file/resource helpers, `configmake.h` paths, callback API in `cpu_map.h`.
- Integration role: Core data-ingest layer used by x86/ppc64/arm drivers to build runtime model databases.
- Risks: Strict XML expectations (missing names/filenames/errors hard-fail); include ordering/content mistakes propagate into all dependent drivers.
- Study notes: Understanding CPU map schema (`vendor`, `feature`, `model`, `include`, grouped includes) is key for extending models safely.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_map.h`
- Purpose: Declares generic CPU map callback type and loader API.
- Important symbols/config: `cpuMapLoadCallback`, `cpuMapLoad(...)`.
- Dependencies: `virxml.h`.
- Integration role: Common interface between map loader and arch-specific parsers.
- Risks: Callback contract misuse can cause parse-time internal errors.
- Study notes: Keep parser callbacks idempotent and duplicate-safe.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_ppc64.c`
- Purpose: PPC64/PPC64LE driver implementing map-backed model/vendor/PVR handling, compatibility checks, baseline, and host probing.
- Important symbols/config: legacy name conversion (`POWER*_v*`), compatibility mode validator (`powerN` vs `POWERN`), PVR-mask matching (`ppc64ModelFindPVR`), driver table `cpuDriverPPC64`.
- Dependencies: `cpu_map` loader, string/parse helpers, PPC data types, generic driver ABI.
- Integration role: Provides concrete compare/decode/getHost/baseline/getModels/getVendor behavior for Power hosts and guests.
- Risks: Baseline is conservative (model-name equality focus); unsupported/unknown vendor-model combos error out; host probing depends on inline asm on powerpc targets.
- Study notes: Key path is `ppc64Compute` for guest-vs-host semantics across modes (`host-model`, `custom`, compatibility mode).

## `sources/virtualization-containers/libvirt/src/cpu/cpu_ppc64.h`
- Purpose: Declares PPC64 driver symbol.
- Important symbols/config: `extern struct cpuArchDriver cpuDriverPPC64`.
- Dependencies: `cpu.h`.
- Integration role: Driver registration.
- Risks: None specific.
- Study notes: Behavior is concentrated in `.c`.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_ppc64_data.h`
- Purpose: Defines PPC64 internal CPU data shape.
- Important symbols/config: `virCPUppc64PVR { value, mask }`, `virCPUppc64Data { len, pvr* }`, `VIR_CPU_PPC64_DATA_INIT`.
- Dependencies: Used in `virCPUData` union and PPC driver.
- Integration role: Represents PVR signature sets for model matching and identity checks.
- Risks: Dynamic array ownership (`pvr`) must be properly copied/freed.
- Study notes: Matching semantics are mask-based, not strict scalar equality.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_riscv64.c`
- Purpose: Minimal RISC-V64 CPU driver.
- Important symbols/config: compare always `IDENTICAL` (delegates runability to QEMU), `update` converts relative host-model CPUs to custom exact, `validateFeatures` always success.
- Dependencies: generic CPU APIs/types.
- Integration role: Provides basic architecture hook so generic layer can proceed without deep RISC-V feature modeling.
- Risks: Lack of detailed feature/model validation may defer errors to hypervisor runtime.
- Study notes: Similar design philosophy to s390/loongarch stubs but with host-model rewrite support.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_riscv64.h`
- Purpose: Declares RISC-V64 driver symbol.
- Important symbols/config: `extern struct cpuArchDriver cpuDriverRiscv64`.
- Dependencies: `cpu.h`.
- Integration role: Registration linkage.
- Risks: None specific.
- Study notes: No extra declarations.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_s390.c`
- Purpose: s390/s390x CPU driver with limited libvirt-side checking and feature-policy validation.
- Important symbols/config: compare always `IDENTICAL` (QEMU runability), `virCPUs390Update` host-model/minimum handling, feature-policy gate (`require`/`disable` only), vendor heuristic (`z*`/`gen*` => IBM).
- Dependencies: generic CPU APIs/types.
- Integration role: Handles CPU XML normalization/update and minimal validation while deferring compatibility enforcement to hypervisor.
- Risks: Broad delegation to QEMU reduces preflight guarantees; unsupported optional/minimum custom semantics produce config errors.
- Study notes: Focus on update path and policy restrictions; compare intentionally non-strict.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_s390.h`
- Purpose: Declares s390 driver symbol.
- Important symbols/config: `extern struct cpuArchDriver cpuDriverS390`.
- Dependencies: `cpu.h`.
- Integration role: Registration linkage.
- Risks: None specific.
- Study notes: No additional API.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_x86.c`
- Purpose: Full-featured x86 backend implementing CPU map parsing, host probing (CPUID/MSR), model decode/encode/translate/baseline/update/live-check, migratability filtering, and test data format/parse.
- Important symbols/config: large map structures (`virCPUx86Map`, models/vendors/features/signatures), internal KVM/Hyper-V feature definitions, CPUID leaf walkers (`cpuidSet*`), compare pipeline (`x86Compute`), decode candidate ranking (`x86DecodeUseCandidate`), model inheritance/aliasing (`ancestor`/`canonical`), removed/added features handling, check-mode (`compatCheck`).
- Dependencies: `cpu_map`, host CPU helpers (`virhostcpu`), endian/buffer/xml/bitmap utilities, optional KVM headers and platform guards.
- Integration role: Primary high-fidelity architecture implementation; many generic APIs in `cpu.c` gain real semantics only via this driver.
- Risks: Complexity is high; correctness depends on CPU map quality, feature bit definitions, and host probing permissions (MSR read best-effort); conditional compilation changes behavior significantly across builds/platforms.
- Study notes: Start with data-flow: `virCPUx86GetHost -> cpuid/msr collection -> x86Decode`; then examine `x86ModelFromCPU` and feature-policy transforms; finally review live-update strictness (`check=full`) and migration blocker handling.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_x86.h`
- Purpose: Public internal declarations for x86 driver plus helper APIs used by other libvirt modules/tests.
- Important symbols/config: `cpuDriverX86`, data mutation helpers (`virCPUx86DataAdd`, `SetSignature`, `SetVendor`), MSR feature filters, `virCPUx86GetAddedFeatures`.
- Dependencies: `cpu.h`, `cpu_x86_data.h`.
- Integration role: Exposes x86-specific utility surface beyond generic CPU API.
- Risks: Callers must respect that helpers operate on internal data encodings and map-defined feature names.
- Study notes: Useful for constructing synthetic x86 `virCPUData` in tests/tooling.

## `sources/virtualization-containers/libvirt/src/cpu/cpu_x86_data.h`
- Purpose: Defines x86 low-level data schema and feature-name constants.
- Important symbols/config: CPUID/MSR structs, `virCPUx86DataItem` union with type tag, `virCPUx86Data` array form, CPUID base constants (`CPUX86_BASIC`, `CPUX86_EXTENDED`), Hyper-V/KVM feature name macros.
- Dependencies: consumed by x86 driver and shared headers.
- Integration role: Canonical in-memory representation for x86 CPU capabilities used across parse/encode/compare/probe.
- Risks: Feature name constants must stay aligned with other subsystems (noted Hyper-V suffix contract with domain config).
- Study notes: Read alongside `x86FeatureParse` and `x86Data*` helpers to understand bit-level semantics.

## `sources/virtualization-containers/libvirt/src/cpu/meson.build`
- Purpose: Build definition for CPU static library.
- Important symbols/config: `cpu_sources` list, `static_library('virt_cpu', ...)`, dependency on `src_dep`, inclusion into `libvirt_libs`.
- Dependencies: Meson build graph and top-level `src_dep`.
- Integration role: Ensures all arch backends plus dispatcher/map loader compile into libvirt.
- Risks: Source list drift (missing new backend file) would silently drop functionality at link/build time.
- Study notes: When adding a CPU backend, this list must be updated consistently with headers/driver registration in `cpu.c`.

