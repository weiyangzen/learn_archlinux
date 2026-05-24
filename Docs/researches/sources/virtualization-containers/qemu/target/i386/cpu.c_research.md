# Research: sources/virtualization-containers/qemu/target/i386/cpu.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/i386/cpu.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/i386/cpu.c/chunk-8773406f3b0e-00001-of-00002_research.md` |
| 2 | 262144-419272 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/i386/cpu.c/chunk-8773406f3b0e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8773406f3b0e-00001-of-00002`

### `sources/virtualization-containers/qemu/target/i386/cpu.c` (chunk `0-262144`, part 1/2)

**Purpose**
- Core x86 CPU description layer for QEMU: maps CPU models, CPUID leaves/subleaves, MSR-exposed feature bits, cache/topology encoding, and XSAVE state layout.
- This chunk is mostly declarative data + encoding helpers; the control flow that applies these tables during CPU realize/init is likely in chunk 2.

**Important symbols / configuration**
- Cache descriptor path:
  - `cpuid2_cache_descriptors[]`, `cpuid2_cache_descriptor()`, `encode_cache_cpuid2()`
  - `encode_cache_cpuid4()`, `encode_cache_cpuid80000005()`, `encode_cache_cpuid80000006()`, `encode_cache_cpuid8000001d()`
- Topology encoding:
  - `encode_topo_cpuid1f()`, `encode_topo_cpuid8000001e()`
  - helpers: `apicid_offset_by_topo_level()`, `num_threads_by_topo_level()`, `max_thread_ids_for_cache()`
- Feature infrastructure:
  - `feature_word_info[FEATURE_WORDS]`: canonical map from feature word -> CPUID/MSR location, names, TCG support, migratability metadata.
  - `feature_dependencies[]`: constraint graph between feature bits (e.g., VMX/SGX/AVX10 dependencies).
  - `is_feature_word_cpuid()` for CPUID feature-word detection.
- XSAVE/XSTATE:
  - `x86_ext_save_areas[]`, `xsave_area_size()`, `x86_cpu_xsave_xcr0_components()`, `x86_cpu_xsave_xss_components()`.
- CPU model definitions:
  - `builtin_x86_defs[]` begins here (legacy + many Intel/AMD generations with versioned variants and per-version property deltas).
  - `X86CPUDefinition`, `X86CPUVersionDefinition`, `X86CPUModel`.
- Compile-time behavior gates:
  - `CONFIG_USER_ONLY`, `CONFIG_LINUX_USER`, `TARGET_X86_64` alter advertised feature sets.
  - `accel_uses_host_cpuid()` depends on `tcg_enabled()`/`qtest_enabled()`.

**Dependencies**
- Strong coupling to QEMU CPU internals and topology helpers (`cpu.h`, `cpu-internal.h`, `hw/i386/topology.h`).
- Hypervisor backends referenced by includes/constants: KVM, HVF, WHPX, TDX/SEV/SGX-related paths.
- Uses many CPUID/MSR bit macros from x86 headers and KVM interface headers.
- Uses QEMU object model/QAPI types for CPU class/model plumbing.

**Integration role**
- Acts as the source of truth for:
  - Which virtual CPU models exist and what they expose.
  - How CPUID/MSR responses are synthesized per model/topology/cache config.
  - Which features are TCG-supported vs host/hypervisor-backed.
  - Migration safety boundaries via `migratable_flags`/`unmigratable_flags`.
- Consumed by CPU realize/configuration paths and user-facing `-cpu` model selection.

**Risks / maintenance hotspots**
- Large hand-maintained tables: easy to introduce silent feature drift or inconsistent model versions.
- Migration compatibility sensitivity: changing defaults/flags in old model versions can break live migration contracts.
- Assertion-heavy cache encoders can abort if cache structs are inconsistent (`size == line*assoc*partitions*sets`, nonzero invariants).
- Legacy/modern leaf interactions are subtle (`CPUID[2]` fallback vs leaf `0x4`/`0x1f`).
- Typo-level hygiene issue: `unmacthed` parameter name in `cpuid2_cache_descriptor()` (works but error-prone for maintenance).

**Study notes**
- Read this file in layers: `feature_word_info` and `feature_dependencies` first, then one CPU model family’s version chain (e.g., `Skylake-Server` or `SapphireRapids`) to understand compatibility evolution.
- Track cache-model overrides (`cache_info`) and `x-force-cpuid-0x1f` version props; they are key to topology/cache fidelity.
- This chunk ends mid-definition (`Opteron_G4`), so final conclusions on complete model list and realize-time behavior require chunk 2.

### Chunk 2: `chunk-8773406f3b0e-00002-of-00002`

## `sources/virtualization-containers/qemu/target/i386/cpu.c` (CHUNK `8773406f3b0e-00002-of-00002`)

### Purpose
This chunk defines late entries of builtin x86 CPU models (notably AMD EPYC generations, Hygon Dhyana, Zhaoxin YongFeng), and implements the core CPUID/feature pipeline used at CPU object init/realize/reset time: model loading, versioned property application, feature expansion, host filtering, CPUID leaf emulation, and QOM property wiring.

### Important symbols and configuration
- Model tables:
  - `builtin_x86_defs[]` entries for `EPYC`, `EPYC-Rome`, `EPYC-Milan`, `EPYC-Genoa`, `EPYC-Turin`, `Dhyana`, `YongFeng`, etc.
  - Per-model `.features[...]`, `.xlevel`, `.model_id`, `.cache_info`, and `.versions` with versioned `PropValue[]`.
- Version handling:
  - `default_cpu_version`, `x86_cpu_model_resolve_version()`, `x86_cpu_apply_version_props()`, `x86_cpu_get_versioned_cache_info()`.
- Feature mutation/filtering:
  - `mark_unavailable_features()`, `mark_forced_on_features()`, `x86_cpu_expand_features()`, `x86_cpu_filter_features()`.
- CPUID emulation:
  - `cpu_x86_cpuid()` huge switch over standard/extended/hypervisor leaves (`0x1`, `0x7`, `0xD`, `0x12`, `0x14`, `0x1F`, `0x24`, `0x29`, `0x800000xx`, `0xC000000x`).
- Realization/reset lifecycle:
  - `x86_cpu_realizefn()`, `x86_cpu_unrealizefn()`, `x86_cpu_reset_hold()`, `x86_cpu_after_reset()`.
- QOM properties:
  - Bit properties auto-registered per feature bit (`x86_cpu_register_feature_bit_props()`), aliases, and high-level knobs in `x86_cpu_properties[]` (e.g. `pmu`, `enforce`, `phys-bits`, `legacy-cache`, Hyper-V flags, `avx10-version`).

### Dependencies
- Accelerator paths: KVM/HVF/WHPX/TCG (`kvm_enabled()`, `hvf_enabled()`, `whpx_enabled()`, `tcg_enabled()`).
- Machine/topology/cache integration: `MachineState`, SMP cache topology helpers, APIC creation/realize.
- Security/virtualization subsystems: SGX, SEV, SVM, Hyper-V feature expansion.
- QEMU object and QAPI infra: QOM property parsing, QAPI lists, QMP CPU definition reporting.
- Static metadata tables defined elsewhere: `feature_word_info`, `feature_dependencies`, `x86_ext_save_areas`, cache descriptors.

### Integration role
This is the central contract layer between:
1. static CPU model definitions,
2. user/machine property overrides,
3. host accelerator capabilities,
4. guest-visible CPUID/MSR surface.

It ensures CPUs are both configurable and runnable by reconciling requested features with host support, then exposing a consistent virtual CPU definition to guest software and QMP tooling.

### Risks and sharp edges
- Compatibility complexity:
  - Legacy `+feat/-feat` parsing and global-state behavior (`plus_features`, `minus_features`) can be ambiguous and order-sensitive.
- Host/guest mismatch:
  - Feature exposure depends heavily on accelerator-specific capability queries; drift can cause migration/runnability failures.
- CPUID leaf coupling:
  - Many leaves are conditionally tied to specific flags; missing synchronization (e.g. PT/SGX/AVX10/APX) can create inconsistent guest-visible state.
- Versioned model semantics:
  - CPU model alias/default-version behavior is compatibility-critical (libvirt/machine-type interactions).
- Vendor-specific behavior:
  - Intel/AMD/Zhaoxin differences (topology, syscall/sysenter, vendor-only leaves) are handled with many conditionals; regression risk is high.

### Study notes
- Read this chunk as a pipeline:
  1. `x86_cpu_load_model()`  
  2. `x86_cpu_expand_features()`  
  3. `x86_cpu_filter_features()`  
  4. `x86_cpu_realizefn()` checks/finalization  
  5. `cpu_x86_cpuid()` runtime exposure.
- For debugging feature issues, inspect:
  - `env->features[]`, `env->user_features[]`, `cpu->filtered_features[]`, and warnings from `mark_unavailable_features()`.
- For model-version behavior, focus on `.versions` in definitions plus `x86_cpu_model_resolve_version()` and property application order.
