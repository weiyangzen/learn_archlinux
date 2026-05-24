# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/attachtype_string.go

Source group: `group-037075-a734a891a8e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/.clang-format`
- **Purpose:** C/BPF C formatting policy for repo test programs and generated artifacts.
- **Important config:** LLVM base; tabs for indent/continuation; `IndentWidth:4`; very high `ColumnLimit`; `SortIncludes:false`; `CommentPragmas:'^go:.*'`; trailing comment alignment disabled.
- **Dependencies:** `clang-format` behavior and LLVM version quirks.
- **Integration role:** Keeps BPF C fixtures stable for tests and docs annotations.
- **Risks / study notes:** Large column limit can hide long-line issues; include-order sorting is intentionally disabled to preserve `linux/bpf.h` before helpers.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/.gitattributes`
- **Purpose:** Overrides Linguist classification.
- **Important config:** `internal/sys/types.go linguist-generated=false`.
- **Dependencies:** GitHub Linguist.
- **Integration role:** Ensures key syscall type file is treated as authored code in stats/review.
- **Risks / study notes:** If file becomes generated later, this flag may mislead contributors.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/.gitignore`
- **Purpose:** Ignore build/test artifacts.
- **Important config:** Ignores binaries, test outputs, coverage; keeps `*_bpf*.o` included.
- **Dependencies:** Go test output conventions and LLVM object outputs.
- **Integration role:** Prevents accidental check-in of transient artifacts while preserving BPF object fixtures.
- **Risks / study notes:** Exception rule for `*_bpf*.o` is deliberate; changing it can break testdata workflows.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/.golangci.yaml`
- **Purpose:** Lint policy.
- **Important config:** `disable-all: true`, then explicit allowlist; `depguard` denies direct `golang.org/x/sys/unix` except selected paths.
- **Dependencies:** `golangci-lint`, `goimports`, `staticcheck`, etc.
- **Integration role:** Enforces internal portability boundary (`internal/unix` wrapper).
- **Risks / study notes:** New packages may fail lint if they import `x/sys/unix` directly.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/.vimto.toml`
- **Purpose:** VM test runtime setup.
- **Important config:** Stable CI kernel image, 2 CPUs, 1G RAM, root user, cgroup2 mount, optional `bpf_testmod`, dmesg clear/read.
- **Dependencies:** `vimto` runner, container image `ghcr.io/cilium/ci-kernels:stable`.
- **Integration role:** Standardizes local kernel test environment.
- **Risks / study notes:** Environment assumptions (root, module availability) may fail on restricted hosts.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/CODEOWNERS`
- **Purpose:** Reviewer/ownership routing.
- **Important symbols:** Global maintainer team plus path-level owners (`features/`, `link/`, `perf/`, etc.).
- **Dependencies:** GitHub CODEOWNERS enforcement.
- **Integration role:** Directs PR review to domain maintainers.
- **Risks / study notes:** Stale handles reduce review effectiveness.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/CODE_OF_CONDUCT.md`
- **Purpose:** Community behavior policy (Contributor Covenant 1.4).
- **Important content:** Standards, enforcement scope, reporting contacts.
- **Dependencies:** Project governance, maintainers.
- **Integration role:** Non-code contributor safety/process baseline.
- **Risks / study notes:** Contact info can stale; doc references older covenant version.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/CONTRIBUTING.md`
- **Purpose:** Entry point to contribution process.
- **Important content:** Redirect to `https://ebpf-go.dev/contributing/`.
- **Dependencies:** External docs site availability.
- **Integration role:** Keeps in-repo guidance minimal and centralized.
- **Risks / study notes:** Link rot is main failure mode.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/LICENSE`
- **Purpose:** MIT license grant/disclaimer.
- **Important content:** Copyright holders (Nathan Sweet, Cloudflare, Cilium authors).
- **Dependencies:** None at runtime.
- **Integration role:** Legal terms for use/distribution.
- **Risks / study notes:** Must remain included in redistributed copies.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/MAINTAINERS.md`
- **Purpose:** Points to canonical maintainer list in cilium/community.
- **Dependencies:** External GitHub file.
- **Integration role:** Avoids duplicated maintainer metadata.
- **Risks / study notes:** External path changes can break discoverability.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/Makefile`
- **Purpose:** Build/test-data generation pipeline for ELF fixtures and codegen.
- **Important symbols/config:** Pinned LLVM tools (`clang-17`, `llvm-strip-17`), containerized builds, `TARGETS` list, `generate`, dual-endian `-target bpfel/bpfeb`.
- **Dependencies:** Docker/Podman, LLVM toolchain, Go generate scripts, testdata image/version files.
- **Integration role:** Produces canonical ELF artifacts consumed by tests and loaders.
- **Risks / study notes:** Toolchain/version drift and container image mismatch can change fixture bytes unexpectedly.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/README.md`
- **Purpose:** Project overview, package map, support channels, requirements.
- **Important content:** Core packages (`asm`, `link`, `ringbuf`, `btf`, etc.), kernel support statement, contribution/help links.
- **Dependencies:** External docs/discussions/slack links.
- **Integration role:** High-level orientation for users and contributors.
- **Risks / study notes:** Requirements/support matrix must track actual code behavior.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/attachtype_string.go`
- **Purpose:** Generated `AttachType.String()` implementation.
- **Important symbols:** `_AttachType_name`, `_AttachType_index`, compile-time constant index checks.
- **Dependencies:** `stringer` generation from `types.go`.
- **Integration role:** Human-readable attach type names for logs/errors.
- **Risks / study notes:** Enum changes require regeneration or string mapping breaks.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/collection.go`
- **Purpose:** Core collection lifecycle: spec mutation, load, assign, dependency resolution.
- **Important symbols:** `CollectionSpec`, `CollectionOptions`, `LoadAndAssign`, `NewCollectionWithOptions`, `collectionLoader`, `resolveKconfig`, `assignValues`.
- **Dependencies:** `asm`, `btf`, internal `kallsyms`, `kconfig`, `linux`, `sys`.
- **Integration role:** Central orchestration layer between ELF parsing and runtime map/program objects.
- **Risks / study notes:** Ownership/Close transfer semantics are subtle; ProgramArray assignment rule prevents tail-call breakage; feature-dependent behavior varies by kernel.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/cpu.go`
- **Purpose:** Parse Linux possible CPU count for per-CPU map sizing.
- **Important symbols:** `PossibleCPU`, `MustPossibleCPU`, `parseCPUs`.
- **Dependencies:** `/sys/devices/system/cpu/possible`.
- **Integration role:** Shared sizing primitive for per-CPU marshaling and map fixups.
- **Risks / study notes:** Parser intentionally rejects multi-range CPU specs; assumes `0-n` format.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/doc.go`
- **Purpose:** Package-level usage and lifecycle guidance.
- **Important content:** Long-running process focus; reference retention/Close warnings; ProgramArray caveat.
- **Dependencies:** None.
- **Integration role:** API contract framing for users.
- **Risks / study notes:** Operational misuse (dropping refs) leads to kernel object disappearance.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/elf_reader.go`
- **Purpose:** Parse ELF+BTF into `CollectionSpec`; resolve symbols/relocations/maps/programs/data sections.
- **Important symbols:** `LoadCollectionSpecFromReader`, `elfCode`, `relocateInstruction`, `loadBTFMaps`, `mapSpecFromBTF`, `getProgType`.
- **Dependencies:** `debug/elf`, `asm`, `btf`, internal `sys`.
- **Integration role:** Front door of object loading pipeline; translates compiler output into library specs.
- **Risks / study notes:** High complexity around relocation/binding combinations, virtual sections (`.kconfig`, `.ksyms`), and backward compatibility with older LLVM outputs.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/elf_sections.go`
- **Purpose:** Generated libbpf-derived section-name → program/attach type mapping table.
- **Important symbols:** `elfSectionDefs` entries covering modern section conventions.
- **Dependencies:** Generated from `internal/cmd/gensections.awk`, internal `sys` enums.
- **Integration role:** Drives `getProgType` behavior in ELF loader.
- **Risks / study notes:** Missing/new kernel section patterns require regeneration to keep parity with libbpf.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/info.go`
- **Purpose:** Program/map metadata introspection with kernel-version-aware getters.
- **Important symbols:** `MapInfo`, `ProgramInfo`, `scanFdInfo`, `Instructions`, `EnableStats`.
- **Dependencies:** `sys.ObjInfo`, `/proc/self/fdinfo`, `btf`, `asm`.
- **Integration role:** Diagnostic and observability API for loaded objects.
- **Risks / study notes:** Partial-field availability is expected; capability requirements (`CAP_BPF`, `CAP_SYS_ADMIN`) affect returned data paths.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/linker.go`
- **Purpose:** In-memory linker/fixup stage for bpf2bpf calls, CO-RE, kfunc/kconfig/ksym resolution.
- **Important symbols:** `splitSymbols`, `flattenPrograms`, `applyRelocations`, `fixupKfuncs`, `resolveKconfigReferences`, `resolveKsymReferences`.
- **Dependencies:** `asm`, `btf`, internal `kallsyms`.
- **Integration role:** Pre-load canonicalization and validation before `BPF_PROG_LOAD`.
- **Risks / study notes:** Weak symbol semantics and module-BTF handling are delicate; poisoning behavior for missing weak kfuncs is intentional.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/map.go`
- **Purpose:** Full map API: create/load/pin/info/lookup/update/batch/iterate/freeze/memory-map.
- **Important symbols:** `MapSpec`, `Map`, `NewMapWithOptions`, `Compatible`, `finalize`, `MapIterator`, batch operations.
- **Dependencies:** `sys` map syscalls, `btf`, per-CPU helpers, feature probes.
- **Integration role:** Core user-facing data-plane abstraction.
- **Risks / study notes:** Many kernel-version and map-type-specific branches; per-CPU sizing, pinned-map compatibility, and iterator behavior under concurrent mutation are common footguns.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/marshalers.go`
- **Purpose:** Encoding/decoding glue between Go values and kernel map syscall buffers.
- **Important symbols:** `marshalMapSyscallInput`, `makeMapSyscallOutput`, per-CPU marshal/unmarshal batch helpers.
- **Dependencies:** `sysenc`, `internal.Align`, CPU count helper.
- **Integration role:** Shared low-level codec used by map APIs.
- **Risks / study notes:** Strict shape expectations for per-CPU slices; alignment/padding mistakes surface as subtle data corruption.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/memory.go`
- **Purpose:** `Memory` abstraction for mmap-backed map access (Array/Arena).
- **Important symbols:** `Memory`, `ErrReadOnly`, `ReadAt`, `WriteAt`, `newMemory`.
- **Dependencies:** `unix.Mmap/Munmap`, map flags/frozen state from kernel.
- **Integration role:** Zero-syscall fast path for supported map types.
- **Risks / study notes:** Concurrency and struct alignment hazards; read-only fallback on frozen/RDONLY_PROG maps is security-critical.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/netlify.toml`
- **Purpose:** Netlify docs build config.
- **Important config:** `base=docs/`, `mkdocs build`, publish `site/`, Python 3.13.
- **Dependencies:** Netlify build environment, MkDocs toolchain.
- **Integration role:** Documentation deployment plumbing.
- **Risks / study notes:** Python/MkDocs dependency drift can break docs deploys.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/prog.go`
- **Purpose:** Program spec/runtime API: load, relocation/fixup pipeline, metadata access, test-run.
- **Important symbols:** `ProgramSpec`, `ProgramOptions`, `newProgramWithOptions`, `Run/Test/Benchmark`, attach target resolution helpers.
- **Dependencies:** `asm`, `btf`, `linux`, `kallsyms`, `sys`, feature tests.
- **Integration role:** Main path from prepared instructions to live kernel program.
- **Risks / study notes:** Verifier-log growth and error heuristics (`errBadRelocation`, `errUnknownKfunc`) are nuanced; attach target lookup can fail on ambiguous symbols/modules.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/syscalls.go`
- **Purpose:** Kernel feature probing and syscall error normalization utilities.
- **Important symbols:** `have*` feature tests, `wrapMapError`, `invalidBPFObjNameChar`, `progLoad`.
- **Dependencies:** runtime kernel behavior, tracefs, `internal.NewFeatureTest`.
- **Integration role:** Capability gating across map/program operations.
- **Risks / study notes:** Probes intentionally tolerate some errors (e.g., EPERM) to avoid false negatives; can still mislead in constrained environments.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/types.go`
- **Purpose:** Core public enums/types/options for map/program/attach/pin/log/batch APIs.
- **Important symbols:** `MapType`, `ProgramType`, `AttachType`, `PinType`, `LoadPinOptions`, helper methods (`canStoreProgram`, etc.).
- **Dependencies:** internal `sys` constants; stringer generation directives.
- **Integration role:** Shared contract used across nearly all package APIs.
- **Risks / study notes:** Enum additions require synchronized updates in generated string files and loaders.

## `sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/types_string.go`
- **Purpose:** Generated `String()` methods for `MapType`, `ProgramType`, `PinType`.
- **Important symbols:** `_MapType_name/index`, `_ProgramType_name/index`, `_PinType_name/index`, compile-time index guards.
- **Dependencies:** `stringer` output tied to `types.go`.
- **Integration role:** Improves diagnostics and error readability.
- **Risks / study notes:** Must regenerate after enum changes to avoid stale string tables.

