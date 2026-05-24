# Research: sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/attachtype_string.go

Source group: `group-028704-743d600f8e86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/.clang-format`
- **Purpose:** C/C++ formatting policy for eBPF C sources and docs-adjacent comments.
- **Important config:** LLVM base, 4-width indent/tab, `SortIncludes: false`, `AlignTrailingComments: false`, `ColumnLimit: 1000`, `CommentPragmas: '^go:.*'`.
- **Dependencies:** `clang-format` behavior; comments indicate constraints from Linux BPF headers and Go compiler directives.
- **Integration role:** Keeps generated/test C artifacts stable and avoids include reordering that would break `linux/bpf.h` vs `bpf_helpers.h`.
- **Risks:** Auto-formatting with different local versions may still drift; non-sorted includes can hide accidental include bloat.
- **Study notes:** The unusually high column limit and include sorting disablement are compatibility-driven, not style preference.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/.gitattributes`
- **Purpose:** Forces Linguist to treat `internal/sys/types.go` as non-generated.
- **Important config:** `linguist-generated=false`.
- **Dependencies:** GitHub Linguist.
- **Integration role:** Affects language stats and review visibility on GitHub.
- **Risks:** None at runtime; metadata-only.
- **Study notes:** Useful for contributor ergonomics, not build behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/.gitignore`
- **Purpose:** Ignores compiled artifacts/test outputs.
- **Important config:** Ignores binaries/libs/object files; keeps `*_bpf*.o` via negation.
- **Dependencies:** Go test output conventions and LLVM/clang artifact names.
- **Integration role:** Prevents noisy commits while preserving relevant eBPF object files.
- **Risks:** Broad `*.o` ignore could hide unexpected object outputs if naming doesn’t match exception.
- **Study notes:** The `!*_bpf*.o` exception is important for checked-in BPF test fixtures.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/.golangci.yaml`
- **Purpose:** Defines lint policy with explicit allowlist.
- **Important config:** `disable-all: true`; enables `goimports`, `gofmt`, `govet`, `staticcheck`, etc.
- **Dependencies:** `golangci-lint` toolchain.
- **Integration role:** Ensures strict but predictable static checks in CI/dev.
- **Risks:** Missing linters by design can allow category gaps.
- **Study notes:** This is intentionally conservative and reproducible.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/.vimto.toml`
- **Purpose:** VM-based kernel test runtime config.
- **Important config:** Stable cilium kernel image, 2 CPUs, 1G RAM, root user, cgroup2 mount, optional `bpf_testmod`.
- **Dependencies:** `vimto`, OCI image `ghcr.io/cilium/ci-kernels:stable`, kernel module availability.
- **Integration role:** Provides reproducible kernel environment for BPF behavior tests.
- **Risks:** Kernel/image drift can change feature coverage; `modprobe` best-effort may mask missing module.
- **Study notes:** `dmesg` clear/read cycle suggests tests rely on clean kernel logs.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/CODEOWNERS`
- **Purpose:** Routing reviews by subsystem.
- **Important symbols:** Global maintainers plus overrides for `features/`, `link/`, `perf/`, `ringbuf/`, `btf/`, `cmd/bpf2go/`.
- **Dependencies:** GitHub CODEOWNERS support.
- **Integration role:** Governance and review quality control.
- **Risks:** Stale ownership may slow merges.
- **Study notes:** Ownership maps closely to package boundaries.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/CODE_OF_CONDUCT.md`
- **Purpose:** Community behavior policy (Contributor Covenant v1.4 based).
- **Important content:** Scope, unacceptable behavior, enforcement contacts.
- **Dependencies:** Project governance process.
- **Integration role:** Non-code policy for contributor safety and moderation.
- **Risks:** Contact addresses may become stale.
- **Study notes:** No technical runtime effect.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/CONTRIBUTING.md`
- **Purpose:** Entry point to external contribution guide.
- **Important config:** Links to `https://ebpf-go.dev/contributing/`.
- **Dependencies:** External docs availability.
- **Integration role:** Keeps repo CONTRIBUTING concise and centralized.
- **Risks:** Broken external link would reduce onboarding quality.
- **Study notes:** Operational documentation is intentionally off-repo.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/LICENSE`
- **Purpose:** MIT license declaration.
- **Important content:** Copyright holders, permission grant, warranty disclaimer.
- **Dependencies:** None.
- **Integration role:** Legal terms for use/redistribution.
- **Risks:** None technical.
- **Study notes:** Permissive licensing supports broad embedding (including vendoring).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/MAINTAINERS.md`
- **Purpose:** Points to central Cilium maintainers list.
- **Important config:** Link to cilium/community maintainers document.
- **Dependencies:** External repo availability.
- **Integration role:** Maintainer discovery.
- **Risks:** External link/version drift.
- **Study notes:** Similar pattern as CONTRIBUTING centralization.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/Makefile`
- **Purpose:** Build/testdata generation pipeline, primarily containerized.
- **Important symbols/config:** `CLANG ?= clang-17`, tool pinning, `container-all`, `generate`, large `TARGETS` list, endianness dual builds (`-target bpfel` / `bpfeb`).
- **Dependencies:** clang/llvm tools, podman/docker, pinned test image/version files, Go generate.
- **Integration role:** Produces ELF fixtures and generated code used across tests/packages.
- **Risks:** Tool/version pin mismatch; symlinked loader outputs can break if target missing.
- **Study notes:** Container-first default reduces host variability; `SortIncludes: false` rationale aligns with C build constraints.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/README.md`
- **Purpose:** High-level project overview and package map.
- **Important content:** Core packages (`asm`, `bpf2go`, `link`, `perf`, `ringbuf`, `features`, `rlimit`, `btf`), requirements (Go support policy, kernel baseline).
- **Dependencies:** External docs/discussions/slack.
- **Integration role:** API discovery and onboarding.
- **Risks:** Human docs can lag implementation.
- **Study notes:** Emphasizes long-running-process usage and minimal runtime deps.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/attachtype_string.go`
- **Purpose:** Generated `String()` implementation for `AttachType`.
- **Important symbols:** `_AttachType_name`, `_AttachType_index`, compile-time constant checks.
- **Dependencies:** `stringer`, enum values from `types.go`.
- **Integration role:** Debug/log readability for attach types.
- **Risks:** Enum changes without regeneration cause compile failure (intended guard).
- **Study notes:** Includes newer attach variants (`TCX`, unix cgroup hooks, netkit, uprobe multi).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/collection.go`
- **Purpose:** Core collection lifecycle: spec manipulation, load/link maps+programs, assignment into structs.
- **Important symbols/config:** `CollectionSpec`, `CollectionOptions`, `MapReplacements`, `RewriteConstants`, `LoadAndAssign`, `collectionLoader`, `resolveKconfig`, `assignValues`.
- **Dependencies:** `asm`, `btf`, `internal/kconfig`, `sysenc`, map/program constructors.
- **Integration role:** Main orchestration layer bridging ELF specs to live kernel objects.
- **Risks:** Ownership/Close semantics are subtle; unassigned `ProgramArray` with contents can break tail calls; reflection assignment errors are runtime-only.
- **Study notes:** Strong defensive checks around replacement compatibility, duplicate assignment, lazy load idempotency, and `.kconfig` resolution.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/cpu.go`
- **Purpose:** Determine possible CPU count from sysfs.
- **Important symbols:** `PossibleCPU()`, `MustPossibleCPU()`, `parseCPUs`.
- **Dependencies:** `/sys/devices/system/cpu/possible` format.
- **Integration role:** Used by per-CPU map marshaling/sizing and perf array fixups.
- **Risks:** Assumes single range `0-n`; rejects multi-range formats.
- **Study notes:** Cached via `sync.OnceValues`; failure path can panic through `MustPossibleCPU`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/doc.go`
- **Purpose:** Package-level operational guidance.
- **Important content:** Lifecycle warning about map/program references and `ProgramArray` behavior.
- **Dependencies:** None.
- **Integration role:** Sets intended usage constraints for API consumers.
- **Risks:** Ignoring lifecycle guidance causes silent detach/unload issues.
- **Study notes:** Complements runtime safeguards in `collection.go`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/elf_reader.go`
- **Purpose:** Parse BPF ELF into `CollectionSpec` (maps, programs, BTF, relocations, virtual sections).
- **Important symbols/config:** `LoadCollectionSpec*`, `elfCode`, `loadRelocations`, `relocateInstruction`, `loadBTFMaps`, `mapSpecFromBTF`, `getProgType`, `.kconfig`/`.ksyms` handling.
- **Dependencies:** `debug/elf`, `asm`, `btf`, kernel constants (`internal/unix`), generated section defs.
- **Integration role:** Entry point for all object-file based workflows.
- **Risks:** Relocation/type binding matrix is complex; malformed ELF/BTF emits many compatibility errors; unsupported patterns return `ErrNotSupported`.
- **Study notes:** Distinguishes classic `maps` and BTF `.maps`; encodes deferred map/program references as string stubs for later resolution.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/elf_sections.go`
- **Purpose:** Generated mapping of ELF section patterns to program/attach types and flags.
- **Important symbols:** `elfSectionDefs` entries, `_SEC_*` semantics consumed by `getProgType`.
- **Dependencies:** `internal/sys` constants; generator from libbpf-derived definitions.
- **Integration role:** Decides load-time `ProgramSpec.Type`, `AttachType`, and flags from section names.
- **Risks:** Drift vs libbpf/kernel naming conventions can misclassify programs.
- **Study notes:** Includes modern families (tcx, netkit, multi-probe, sleepable variants).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/info.go`
- **Purpose:** Read map/program metadata via `BPF_OBJ_GET_INFO_BY_FD` with `/proc/self/fdinfo` fallback.
- **Important symbols:** `MapInfo`, `ProgramInfo`, getters with `(value, bool)`, `Instructions()` decoding with optional BTF metadata, `EnableStats`.
- **Dependencies:** `sys.ObjInfo`, `btf` handles/parsers, procfs format.
- **Integration role:** Runtime introspection and diagnostics.
- **Risks:** Kernel/capability dependent fields; parsing proc fallback can be incomplete; instruction metadata requires extra privilege.
- **Study notes:** Two-call `ProgInfo` pattern handles variable-length fields safely.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/linker.go`
- **Purpose:** Program linking/fixups: bpf-to-bpf flattening, CO-RE application, kfunc/kconfig fixups, final validation.
- **Important symbols:** `flattenPrograms`, `applyRelocations`, `fixupKfuncs`, `resolveKconfigReferences`, `fixupAndValidate`, `splitSymbols`.
- **Dependencies:** `asm`, `btf`, kernel/module BTF loading.
- **Integration role:** Final transformation layer before `BPF_PROG_LOAD`.
- **Risks:** Missing/ambiguous kfuncs and weak symbol behavior are subtle; incorrect fixups lead verifier failures.
- **Study notes:** Uses metadata tags on instructions as an internal contract between ELF parsing and load-time fixup.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/map.go`
- **Purpose:** Full map API: create/load/pin/update/lookup/delete/iterate/batch and spec compatibility logic.
- **Important symbols/config:** `MapSpec`, `Map`, `Compatible`, `NewMapWithOptions`, `finalize`, per-CPU handling, batch APIs, iterator semantics.
- **Dependencies:** `sys` map syscalls, `sysenc` marshaling, BTF optional KV metadata, feature checks from `syscalls.go`.
- **Integration role:** Primary map abstraction used throughout collection/program workflows.
- **Risks:** Per-CPU shape requirements easy to misuse; iterator under concurrent mutation may skip/repeat; map-of-map/program value typing must match map type.
- **Study notes:** Rich error wrapping gives practical hints (memlock, unsupported flags, ringbuf sizing).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/marshalers.go`
- **Purpose:** Serialization/deserialization helpers for map syscall I/O, especially per-CPU and batch-per-CPU buffers.
- **Important symbols:** `marshalMapSyscallInput`, `appendPerCPUSlice`, `marshalPerCPUValue`, `unmarshalPerCPUValue`.
- **Dependencies:** `sysenc`, `internal.Align`, `PossibleCPU`.
- **Integration role:** Shared correctness-critical plumbing for map APIs.
- **Risks:** Reflection-based shape mismatches fail at runtime; per-CPU length checks are strict.
- **Study notes:** Uses 8-byte stride alignment per kernel per-CPU map ABI.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/netlify.toml`
- **Purpose:** Docs deployment config.
- **Important config:** Build from `docs/`, publish `site/`, command `mkdocs build`.
- **Dependencies:** Netlify + MkDocs.
- **Integration role:** Static docs hosting pipeline.
- **Risks:** Docs build can fail independently of Go code health.
- **Study notes:** No runtime code impact.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/prog.go`
- **Purpose:** Program API: load/clone/pin/info/run/test/benchmark, CO-RE and attach-target resolution, verifier-log handling.
- **Important symbols/config:** `ProgramSpec`, `ProgramOptions`, `newProgramWithOptions`, `RunOptions`, `SanitizeName`, `findProgramTargetInKernel`, `BindMap`.
- **Dependencies:** `asm`, `btf`, kallsyms/module lookup, linker fixups, syscalls.
- **Integration role:** Central executable unit lifecycle, from spec to loaded kernel program.
- **Risks:** Kernel/version/privilege variance is high; attach-target ambiguity blocked explicitly; verifier-log auto-growth loop must handle large logs.
- **Study notes:** Error heuristics detect bad CO-RE/kfunc cases via verifier tail patterns; supports fallback behaviors for older kernels.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/syscalls.go`
- **Purpose:** Low-level syscall helpers and kernel feature detection probes.
- **Important symbols:** prewrapped syscall errors, `wrapMapError`, `invalidBPFObjNameChar`, `have*` feature tests (`batch`, `nested maps`, `probe_read_kernel`, `bpf2bpf`, etc.).
- **Dependencies:** `internal.NewFeatureTest`, `sys` syscall wrappers, tracefs for syscall-wrapper probe.
- **Integration role:** Capability gating and normalized error surface for higher APIs.
- **Risks:** Feature probes may fail for env/permission reasons and be interpreted as unsupported.
- **Study notes:** Many high-level behaviors in `map.go`/`prog.go` hinge on these probes.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/types.go`
- **Purpose:** Public enums and option structs for map/program/attach/pin/log/batch APIs.
- **Important symbols:** `MapType`, `ProgramType`, `AttachType`, `PinType`, `LoadPinOptions`, `BatchOptions`, `LogLevel*`; helper methods (`canStoreMap`, `hasPerCPUValue`).
- **Dependencies:** Kernel numeric constants via `internal/sys` and `internal/unix`.
- **Integration role:** Type-safe public contract across the library.
- **Risks:** Enum growth requires regeneration for stringers and downstream assumptions.
- **Study notes:** `AttachNone` alias equals ingress constant (value 0), so semantics rely on context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/types_string.go`
- **Purpose:** Generated `String()` methods for `MapType`, `ProgramType`, `PinType`.
- **Important symbols:** packed name/index tables and compile-time constant guards.
- **Dependencies:** `stringer` output tied to `types.go`.
- **Integration role:** Human-readable diagnostics/logging.
- **Risks:** Stale generation breaks compile or string outputs.
- **Study notes:** Guards intentionally force regeneration on enum value changes.

