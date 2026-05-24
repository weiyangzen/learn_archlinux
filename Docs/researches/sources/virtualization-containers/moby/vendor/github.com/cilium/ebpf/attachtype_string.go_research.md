# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/attachtype_string.go

Source group: `group-033055-6b179fd83fca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/.clang-format`
- Purpose: C/C++ style policy for eBPF C test/program sources and generated C-side artifacts.
- Important config: LLVM base, 4-width tabs/indent, `UseTab: ForContinuationAndIndentation`, `SortIncludes: false`, `ColumnLimit: 1000`, `CommentPragmas: '^go:.*'`.
- Dependencies: `clang-format` behavior; comments indicate constraints from Go compiler pragmas and Linux header include ordering.
- Integration role: Used by `Makefile` `format` target over `*.c`.
- Risks: Disabling include sorting is intentional; changing it can break required header order (`linux/bpf.h` before helpers).
- Study notes: Formatting policy encodes cross-toolchain compatibility concerns, not just style.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/.gitattributes`
- Purpose: Marks `internal/sys/types.go` as not generated for Linguist classification.
- Important config: `linguist-generated=false`.
- Dependencies: GitHub Linguist.
- Integration role: Affects repo language stats and file presentation.
- Risks: Misclassification can hide key low-level syscall type code in reviews.
- Study notes: Small metadata file with contribution/discovery impact.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/.gitignore`
- Purpose: Ignore build/test artifacts.
- Important config: ignores binaries/libs/objects, keeps `*_bpf*.o`, ignores `*.test`, `*.out`.
- Dependencies: Go test and C/LLVM build outputs.
- Integration role: Prevents accidental artifact commits while preserving BPF object patterns needed in repo workflows.
- Risks: Over-broad `*.o` could hide useful artifacts; explicit negate rule mitigates.
- Study notes: Tailored for mixed Go + eBPF C workflows.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/.golangci.yaml`
- Purpose: Lint policy for Go code quality and dependency constraints.
- Important config: disables all linters then enables curated set; `goimports` local prefix; `depguard` rule forbids `golang.org/x/sys/unix` outside exceptions.
- Dependencies: `golangci-lint`, project `internal/unix` wrapper.
- Integration role: Enforces portability/abstraction boundaries and static hygiene.
- Risks: Strict depguard can break external/example/doc code unless exclusions stay accurate.
- Study notes: Signals architectural intent: syscall access should funnel through internal package.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/.vimto.toml`
- Purpose: VM-based test environment config.
- Important config: kernel image `ghcr.io/cilium/ci-kernels:stable`, 2 CPUs, 1G RAM, root user, cgroup2 mount, optional `bpf_testmod`, dmesg clear/read.
- Dependencies: vimto runner, kernel container image, `modprobe`.
- Integration role: Reproducible kernel test setup/teardown for BPF feature validation.
- Risks: Assumes privileged VM context and module availability.
- Study notes: Setup/teardown dmesg handling suggests debugging-first workflow.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/CODEOWNERS`
- Purpose: Ownership routing for reviews.
- Important config: default maintainers plus path owners (`features`, `link`, `perf`, `ringbuf`, `btf`, `cmd/bpf2go`, `docs`).
- Dependencies: GitHub CODEOWNERS semantics.
- Integration role: Ensures domain experts review sensitive subsystems.
- Risks: Stale ownership can bottleneck or lower review quality.
- Study notes: Ownership aligns with package boundaries.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/CODE_OF_CONDUCT.md`
- Purpose: Community behavior policy (Contributor Covenant v1.4).
- Important config: standards, enforcement contacts, scope.
- Dependencies: Project governance process.
- Integration role: Non-code but critical contributor contract.
- Risks: Contact details can age; enforcement ambiguity if not maintained.
- Study notes: Standard policy, minimal project-specific mechanics.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/CONTRIBUTING.md`
- Purpose: Entry point pointing contributors to hosted guide.
- Important config: external URL `https://ebpf-go.dev/contributing/`.
- Dependencies: Website documentation availability.
- Integration role: Keeps in-repo file minimal; canonical docs live externally.
- Risks: Broken external links reduce onboarding.
- Study notes: Documentation source-of-truth is off-repo.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/LICENSE`
- Purpose: MIT license grant and warranty disclaimer.
- Important symbols: copyright attribution spans Nathan Sweet, Cloudflare, Cilium authors.
- Dependencies: Legal compliance for redistribution.
- Integration role: Defines usage rights for vendored code.
- Risks: Downstream must retain notice text.
- Study notes: Permissive license suitable for embedding/vendor use.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/MAINTAINERS.md`
- Purpose: Points to Cilium community maintainers file.
- Important config: external reference URL.
- Dependencies: Upstream community repo.
- Integration role: Delegates maintainer list management upstream.
- Risks: External drift if URL/path changes.
- Study notes: Governance centralized outside this module.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/Makefile`
- Purpose: Build/testdata generation pipeline for BPF ELF artifacts and Go codegen.
- Important symbols/config: tool pins (`clang-17`, `llvm-strip-17`), containerized builds, `TARGETS` list, `all`, `container-all`, `generate`, endian-specific ELF outputs.
- Dependencies: clang/llvm, Go generate, Docker/Podman, testdata docker image/version files.
- Integration role: Produces fixtures and generated types relied on tests and runtime loading paths.
- Risks: Toolchain version pin drift; host/container mismatch; broad `find ... -delete` in `clean`.
- Study notes: Build path prefers reproducibility via container and supports multiple clang versions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/README.md`
- Purpose: High-level project overview and package index.
- Important content: package map (`asm`, `bpf2go`, `link`, `perf`, `ringbuf`, `features`, `rlimit`, `btf`, `pin`), requirements (supported Go + kernel support baseline).
- Dependencies: external docs/discussions/slack.
- Integration role: User-facing map of subsystem responsibilities.
- Risks: External links/channels may stale; kernel support language is broad.
- Study notes: Emphasizes minimal runtime dependencies and long-running process suitability.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/attachtype_string.go`
- Purpose: Generated `String()` for `AttachType`.
- Important symbols: `_AttachType_name`, `_AttachType_index`, compile-time index guards.
- Dependencies: `stringer` generation from `types.go`.
- Integration role: Human-readable attach type names for logs/errors.
- Risks: Enum/value drift if regeneration skipped.
- Study notes: Includes sparse/non-monotonic constants (e.g., session value jump), so generated table is safer than hand-maintained switch.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/collection.go`
- Purpose: Core collection lifecycle: spec copy/assignment, lazy loading, map/program/variable instantiation, deferred map population.
- Important symbols: `CollectionSpec`, `Collection`, `CollectionOptions`, `MapReplacements`, `LoadAndAssign`, `newCollectionLoader`, `populateDeferredMaps`, `resolveKconfig`.
- Dependencies: `asm`, `btf`, internal `kallsyms`, `kconfig`, `linux`, `sys`.
- Integration role: Orchestrates how parsed ELF specs become live kernel resources and are bound into user structs.
- Risks: ownership transfer semantics are subtle; unassigned populated `ProgramArray` can break tail calls; variable behavior depends on kernel mmap support.
- Study notes: Key to understand resource lifetime and lazy dependency loading; deprecations (`RewriteMaps`, `RewriteConstants`) point to newer APIs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/cpu.go`
- Purpose: Determine possible CPU count from kernel sysfs format.
- Important symbols: `PossibleCPU`, `MustPossibleCPU`, `parseCPUs`.
- Dependencies: `/sys/devices/system/cpu/possible`, `sync.OnceValues`.
- Integration role: Used for per-CPU map sizing/marshalling and perf/CPU map fixups.
- Risks: Parser intentionally rejects multi-range specs; assumes `0-n` format.
- Study notes: Cached once; failures propagate into map creation and per-CPU operations.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/doc.go`
- Purpose: Package-level behavioral contract and lifecycle warnings.
- Important content: long-running process design, close semantics, `ProgramArray` caveat.
- Dependencies: none (docs).
- Integration role: Sets expectations for API users around fd lifetime and kernel object persistence.
- Risks: Ignoring close/reference guidance can cause silent runtime breakage.
- Study notes: Explains why collection assignment and ownership transfer APIs are strict.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/elf_reader.go`
- Purpose: Parse ELF+BTF into `CollectionSpec`, including sections, symbols, relocations, map/program/variable extraction.
- Important symbols: `LoadCollectionSpec*`, `elfCode`, `relocateInstruction`, `loadBTFMaps`, `mapSpecFromBTF`, `loadDataSections`, `getProgType`.
- Dependencies: `debug/elf`, `asm`, `btf`, internal ELF helpers, `sys`.
- Integration role: Front door from compiled BPF object to in-memory specs consumed by loader/linker.
- Risks: relocation/type/binding compatibility matrix is complex; many kernel/compiler version edge cases; strict validation can fail on unusual toolchains.
- Study notes: This file carries most libbpf-compat parsing logic and virtual section handling (`.kconfig`, `.ksyms`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/elf_sections.go`
- Purpose: Generated mapping of ELF section patterns to program/attach types and flags.
- Important symbols: `elfSectionDefs` entries (kprobe/uprobe/xdp/cgroup/etc).
- Dependencies: internal syscall constants from `internal/sys`; generated from upstream/libbpf-derived data.
- Integration role: Consumed by `getProgType` to classify program sections during ELF load.
- Risks: Kernel/libbpf evolution requires regeneration to keep attach semantics correct.
- Study notes: Canonical compatibility table; avoid manual edits.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/info.go`
- Purpose: Introspection APIs for map/program metadata from kernel (`ObjInfo` and `/proc/self/fdinfo` fallback).
- Important symbols: `MapInfo`, `ProgramInfo`, getters with `(value, bool)`, `Instructions()`, `LineInfos()`, `FuncInfos()`, `EnableStats`.
- Dependencies: `sys.ObjInfo`, procfs parsing, `btf`, capabilities (`CAP_BPF`, `CAP_SYS_ADMIN` behavior).
- Integration role: Diagnostics/observability layer used post-load and for tooling.
- Risks: partial field availability across kernels; permission-dependent data; two-pass ObjInfo complexity.
- Study notes: Strong pattern for optional kernel fields and compatibility-safe API design.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/linker.go`
- Purpose: Internal linker/fixup pipeline for function references, CO-RE relocations, kfunc/kconfig/ksym resolution.
- Important symbols: `flattenPrograms`, `fixupAndValidate`, `fixupKfuncs`, `resolveKconfigReferences`, `resolveKsymReferences`, `splitSymbols`.
- Dependencies: `asm`, `btf`, internal `kallsyms`, kernel/module BTF loading.
- Integration role: Final instruction rewriting before `BPF_PROG_LOAD`; ensures symbols/metadata become kernel-loadable bytecode.
- Risks: weak vs strong symbol behavior, module BTF lookup failures, compatibility checks can fail late.
- Study notes: Critical bridge between parsed metadata and verifier-acceptable instruction stream.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/map.go`
- Purpose: Map spec/model, creation, pinning, CRUD, iteration, batch ops, per-CPU handling, finalize/freeze logic.
- Important symbols: `MapSpec`, `Map`, `MapOptions`, `Compatible`, `NewMapWithOptions`, `Lookup/Update/Delete`, batch APIs, `MapIterator`.
- Dependencies: `sys` map syscalls, `sysenc` marshalling, `btf`, feature probes (`have*`), CPU helpers.
- Integration role: Primary user-facing map API and backing for collection loading.
- Risks: per-CPU slice shape requirements; cursor reuse constraints in batch API; finalize freezes `.rodata/.kconfig`; pinned-map compatibility checks can fail at runtime.
- Study notes: Large surface area; focus on marshal/unmarshal rules and lifecycle (Clone/Pin/Close).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/marshalers.go`
- Purpose: Shared serialization logic for map syscalls, especially per-CPU and batched value layouts.
- Important symbols: `marshalMapSyscallInput`, `makeMapSyscallOutput`, `marshalPerCPUValue`, `unmarshalPerCPUValue`, batch counterparts.
- Dependencies: `sysenc`, reflection, `PossibleCPU`, alignment helper.
- Integration role: Correct byte layout boundary between Go values and kernel expectations.
- Risks: incorrect slice lengths/types produce runtime errors; alignment rules are critical.
- Study notes: Central to avoiding subtle per-CPU corruption bugs.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/memory.go`
- Purpose: `mmap`-based shared-memory access abstraction for mmapable map types.
- Important symbols: `Memory`, `ErrReadOnly`, `newMemory`, `ReadAt`, `WriteAt`, `ReadOnly`.
- Dependencies: `unix.Mmap/Munmap`, runtime finalizer.
- Integration role: Alternative fast path to syscall-based map access for `Array`/`Arena`.
- Risks: coherence/synchronization pitfalls; RO fallback on frozen/RDONLY maps; finalizer panic on unmap error.
- Study notes: Uses defensive RO remap behavior consistent with verifier immutability assumptions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/netlify.toml`
- Purpose: Netlify docs build configuration.
- Important config: build from `docs/`, publish `site/`, run `mkdocs build`, Python 3.13.
- Dependencies: Netlify, MkDocs, Python runtime.
- Integration role: Automates docs site generation/deployment.
- Risks: Python/MkDocs version drift can break builds.
- Study notes: Docs pipeline is isolated from Go build pipeline.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/prog.go`
- Purpose: Program spec/model, load pipeline, verifier log handling, attach target resolution, run/test/benchmark APIs.
- Important symbols: `ProgramSpec`, `ProgramOptions`, `NewProgramWithOptions`, `run`, `LoadPinnedProgram`, attach helpers (`findProgramTargetInKernel` etc).
- Dependencies: `asm`, `btf`, linker fixups, kernel feature probes, kallsyms/module resolution.
- Integration role: Central API for converting rewritten instructions into live kernel programs and exercising them.
- Risks: verifier errors are nuanced; CO-RE/kfunc heuristics may misclassify; attach-type mismatches fail at load.
- Study notes: Understand staged load retries with dynamic verifier log sizing and fallback behaviors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/syscalls.go`
- Purpose: Feature probes and syscall error normalization helpers.
- Important symbols: `haveNestedMaps`, `haveMmapableMaps`, `haveBatchAPI`, `haveBPFToBPFCalls`, `wrapMapError`, `invalidBPFObjNameChar`.
- Dependencies: internal feature-test framework, `sys` syscall wrappers, kernel behavior checks.
- Integration role: Guards higher-level APIs with capability/version detection and clearer errors.
- Risks: probe behavior depends on kernel error conventions; false negatives possible on constrained systems.
- Study notes: Many API branches in `map.go`/`prog.go` rely on these probe outcomes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/types.go`
- Purpose: Core public enums/types/options for maps, programs, attach/pin/loading/logging.
- Important symbols: `MapType`, `ProgramType`, `AttachType`, `PinType`, `LoadPinOptions`, `BatchOptions`, `LogLevel`.
- Dependencies: kernel constants from `internal/sys`, `stringer` generation.
- Integration role: Type contract for nearly all public APIs.
- Risks: enum expansion requires synchronized stringers and parser tables.
- Study notes: helper methods (`canStoreMap`, `canHaveValueSize`, etc.) encode kernel semantics used across loaders.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/types_string.go`
- Purpose: Generated `String()` methods for `MapType`, `ProgramType`, `PinType`.
- Important symbols: name/index tables and compile-time guards.
- Dependencies: `stringer` generation.
- Integration role: Improves diagnostics, logging, and error readability across package.
- Risks: stale generation after enum edits.
- Study notes: Generated tables avoid switch maintenance errors for dense enums.

