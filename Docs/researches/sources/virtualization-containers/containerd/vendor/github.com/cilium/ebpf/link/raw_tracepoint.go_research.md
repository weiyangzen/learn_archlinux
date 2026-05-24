# Research: sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/raw_tracepoint.go

Source group: `group-028714-782029518d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/anchor.go`
- **Purpose:** Defines `Anchor`, a positioning abstraction for multi-attachment APIs (before/after/replace relative to program or link).
- **Important symbols/config:** `anchorFlags`; constructors `Head`, `Tail`, `Before*/After*/Replace*`; concrete `anchor{target, position}` with dynamic target typing.
- **Dependencies:** `ebpf.Program`, `ebpf.ProgramID`, link `ID`, and `sys` BPF flags (`BPF_F_BEFORE/AFTER/REPLACE/ID/LINK_MPROG`).
- **Integration role:** Shared by attach/detach paths (`RawAttachProgram`, `AttachTCX`, `AttachNetkit`) to encode relative insertion semantics.
- **Risks:** Runtime type-switch on `any` target can fail (`invalid target %T`); closed FDs surface as `sys.ErrClosedFd`; wrong flag combinations can alter attach semantics.
- **Study notes:** Understand how `BPF_F_LINK_MPROG` flips `fdOrID` meaning from program to link, and why replace-by-fd fallback matters on older kernels.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/cgroup.go`
- **Purpose:** High-level cgroup program attachment with automatic fallback from `bpf_link` to legacy `BPF_PROG_ATTACH`.
- **Important symbols/config:** `CgroupOptions`; internal flags `flagAllowOverride`, `flagAllowMulti`, `flagReplace`; types `linkCgroup` and `progAttachCgroup`.
- **Dependencies:** `os.Open` cgroup path, `AttachRawLink`, `RawAttachProgram/RawDetachProgram`, feature probes (`haveProgAttachReplace`), `sys.ObjInfo`.
- **Integration role:** Provides a compatibility layer: modern link-based attach when possible, legacy emulation when not.
- **Risks:** Legacy fallback cannot pin/unpin/info; `Update` path mixes clone and attach state and is sensitive to multi-mode kernel support; resource ownership differs by implementation.
- **Study notes:** Track lifecycle rules around cloned program handles and retained cgroup FD for `Update()` correctness.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/doc.go`
- **Purpose:** Package-level doc stub for `link`.
- **Important symbols/config:** None beyond package comment.
- **Dependencies:** None.
- **Integration role:** GoDoc entry point.
- **Risks:** None.
- **Study notes:** Not functional code.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/iter.go`
- **Purpose:** Attaches and opens BPF iterators (`bpf_iter`) via link APIs.
- **Important symbols/config:** `IterOptions{Program, Map}`, `AttachIter`, `Iter.Open`, `bpfIterLinkInfoMap`.
- **Dependencies:** `sys.LinkCreateIter`, `sys.IterCreate`, unsafe pointer marshaling, `haveBPFLink`.
- **Integration role:** Bridges tracing-style iterator programs to streamable `io.ReadCloser`.
- **Risks:** Unsafe struct/pointer sizing must match kernel ABI; closed program/map FDs fail early.
- **Study notes:** Iterator has two phases: link creation then per-read-instance creation (`IterCreate`).

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/kprobe.go`
- **Purpose:** Single-symbol kprobe/kretprobe attachment with PMU-first and tracefs fallback.
- **Important symbols/config:** `KprobeOptions` (`Cookie`, `Offset`, `RetprobeMaxActive`, `TraceFSPrefix`), `Kprobe`, `Kretprobe`, `kprobe`, `pmuProbe`, `tracefsProbe`.
- **Dependencies:** `tracefs`, `internal.PlatformPrefix`, `unix.PerfEventOpen`, `attachPerfEvent`, syscall error mapping.
- **Integration role:** Core probing path for kernel function entry/return tracing.
- **Risks:** Kernel/version behavior differences (`EINVAL` vs `ENOENT`, dot-symbol handling, arch-specific offset failures); fallback path complexity; global tracefs event cleanup sensitivity.
- **Study notes:** Error normalization is a major design element; read comments tied to specific kernel commits.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/kprobe_multi.go`
- **Purpose:** Batch attach to many kernel symbols/addresses using one `kprobe_multi` link.
- **Important symbols/config:** `KprobeMultiOptions{Symbols, Addresses, Cookies}`, `KprobeMulti`, `KretprobeMulti`, feature probe `haveBPFLinkKprobeMulti`.
- **Dependencies:** `sys.LinkCreateKprobeMulti`, kernel flag `BPF_F_KPROBE_MULTI_RETURN`, `asm` test program for probing support.
- **Integration role:** High-scale alternative to repeated single kprobe attaches.
- **Risks:** Strict input shape constraints; partial symbol resolution failures map to `ESRCH`; update unsupported.
- **Study notes:** Kernel support depends on both version and config (`CONFIG_FPROBE`).

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/link.go`
- **Purpose:** Defines the main `Link` abstraction, raw link mechanics, typed info wrappers, and kernel link iteration.
- **Important symbols/config:** `Link` interface, `RawLink`, `AttachRawLink`, `UpdateArgs`, `Info` and extra-type accessors, `wrapRawLink`, `Iterator`.
- **Dependencies:** `sys` link syscalls (`LinkCreate`, `LinkUpdate`, `ObjInfo`, `LinkGet*`), `internal.Pin/Unpin`, `btf.TypeID`.
- **Integration role:** Foundation layer used by all specific attach types; centralizes pinning, updating, and type specialization.
- **Risks:** `wrapRawLink` relies on accurate kernel-reported type; `UpdateArgs` assumes non-nil `New`; iterator has race windows where IDs disappear.
- **Study notes:** Distinguish generic `RawLink.Info()` vs specialized `Info()` methods for type-specific metadata.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/netfilter.go`
- **Purpose:** Attach netfilter-type BPF programs via dedicated link-create API.
- **Important symbols/config:** `NetfilterOptions`, `NetfilterAttachFlags`, `AttachNetfilter`, `netfilterLink.Info`.
- **Dependencies:** `sys.LinkCreateNetfilter`, `sys.ObjInfo`.
- **Integration role:** Exposes hook family/hook number/priority based attachment for netfilter pipeline.
- **Risks:** Program type must be `ebpf.Netfilter`; `Update` unsupported.
- **Study notes:** Distinguish generic link `Flags` vs `NetfilterFlags` (protocol-level behavior like defrag flag).

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/netkit.go`
- **Purpose:** Attach programs to Netkit hooks with optional anchored ordering and revision checks.
- **Important symbols/config:** `NetkitOptions{Interface, Program, Attach, Anchor, ExpectedRevision, Flags}`, `AttachNetkit`.
- **Dependencies:** `sys.LinkCreateNetkit`, anchor encoding, feature probe `haveNetkit`, `runtime.KeepAlive`.
- **Integration role:** Newer interface attach path similar to TCX model.
- **Risks:** Disallows direct anchor flags in `Flags`; closed/invalid program FD issues surface at syscall; kernel support is recent.
- **Study notes:** `KeepAlive` protects against premature GC while kernel consumes attr pointers/references.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/netns.go`
- **Purpose:** Attach specific program types to a network namespace.
- **Important symbols/config:** `NetNsLink`, `AttachNetNs`; type-to-attach mapping (`FlowDissector`/`SkLookup`).
- **Dependencies:** `AttachRawLink`, `sys.ObjInfo`.
- **Integration role:** Thin adapter selecting correct attach type for netns use-cases.
- **Risks:** Only two program types supported; invalid type returns explicit error.
- **Study notes:** Mapping is intentionally narrow to enforce kernel API compatibility.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/perf_event.go`
- **Purpose:** Common perf-event attachment backend for tracepoint/kprobe/uprobe flows with link-vs-ioctl fallback.
- **Important symbols/config:** `perfEvent`, `PerfEvent` interface, `perfEventLink`, `perfEventIoctl`, `attachPerfEvent`, `attachPerfEventLink`, `attachPerfEventIoctl`, `openTracepointPerfEvent`, feature probe `haveBPFLinkPerfEvent`.
- **Dependencies:** `unix` perf ioctls, `sys.LinkCreatePerfEvent`, `tracefs.Event`, runtime finalizers.
- **Integration role:** Central lifecycle management for perf FDs and optional tracefs event objects.
- **Risks:** Different capabilities by mode (ioctl path lacks pin/update/info/cookies); finalizer-based cleanup is backup, not replacement for explicit close.
- **Study notes:** Understand ownership: `perfEventLink.Close()` must close both link FD and underlying perf event when present.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/program.go`
- **Purpose:** Low-level wrappers for `BPF_PROG_ATTACH` and `BPF_PROG_DETACH`.
- **Important symbols/config:** `RawAttachProgramOptions`, `RawDetachProgramOptions`, `RawAttachProgram`, `RawDetachProgram`.
- **Dependencies:** `sys.ProgAttach/ProgDetach`, anchor translation, feature probe `haveProgAttach`.
- **Integration role:** Legacy/non-link attach path and explicit program-level control used by cgroup fallback and other low-level workflows.
- **Risks:** Caller can misuse flags unless using `Anchor`; replace path has compatibility branch (`ReplaceBpfFd`).
- **Study notes:** `ExpectedRevision` and anchor-relative fields support mprog-style concurrency control and ordering.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/query.go`
- **Purpose:** Query currently attached programs (and optional link IDs) for a target/attach type.
- **Important symbols/config:** `QueryOptions`, `QueryResult`, `AttachedProgram`, `QueryPrograms`, `HaveLinkInfo`, `LinkID`.
- **Dependencies:** `sys.ProgQuery` two-pass pattern, unsafe pointer slices, feature probe `haveProgQuery`.
- **Integration role:** Introspection utility for multi-attach states and revision tracking.
- **Risks:** TOCTOU between sizing and fetch calls (`attr.Count` can change); link IDs only available for attach types supporting revisioned mprog info.
- **Study notes:** Revision is both change counter and feature signal for link-ID availability.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/raw_tracepoint.go`
- **Purpose:** Attach raw tracepoint programs, with compatibility for pre-`bpf_link` kernels.
- **Important symbols/config:** `RawTracepointOptions`, `AttachRawTracepoint`, `simpleRawTracepoint`, `rawTracepoint`.
- **Dependencies:** `sys.RawTracepointOpen`, `haveBPFLink`.
- **Integration role:** Provides tracepoint attachment path that can return either link-backed or plain-fd-backed object depending on kernel.
- **Risks:** Legacy `simpleRawTracepoint` cannot pin/info/update.
- **Study notes:** Returned concrete type behavior differs by kernel capabilities even though both satisfy `Link`.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/socket_filter.go`
- **Purpose:** Attach/detach classic socket filter BPF programs via socket options.
- **Important symbols/config:** `AttachSocketFilter`, `DetachSocketFilter`.
- **Dependencies:** `syscall.Conn`, `SyscallConn.Control`, `unix.SetsockoptInt` with `SO_ATTACH_BPF` / `SO_DETACH_BPF`.
- **Integration role:** Non-link API path for per-socket filtering.
- **Risks:** No `Link` object/lifecycle abstraction; caller must manage socket lifetime and program compatibility.
- **Study notes:** Control callback pattern is required to safely access fd from Go net types.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/syscalls.go`
- **Purpose:** Declares link type constants and kernel feature probes used across package.
- **Important symbols/config:** `Type` aliases; constants for all link kinds; feature tests `haveProgAttach`, `haveProgAttachReplace`, `haveBPFLink`, `haveProgQuery`, `haveTCX`, `haveNetkit`.
- **Dependencies:** `internal.NewFeatureTest`, synthetic minimal programs via `asm`, syscall error heuristics.
- **Integration role:** Capability gatekeeper enabling graceful fallback and clear `ErrNotSupported` behavior.
- **Risks:** Feature detection depends on expected errno ordering (e.g., `EBADF`, `EINVAL`, `ENODEV`); kernel quirks can affect probe reliability.
- **Study notes:** Read these probes first to understand why higher-level attach paths branch the way they do.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/tcx.go`
- **Purpose:** Attach programs to TCX hooks (traffic control link model) with anchor/revision support.
- **Important symbols/config:** `TCXOptions`, `AttachTCX`, `tcxLink.Info`.
- **Dependencies:** `sys.LinkCreateTcx`, anchor encoding, `haveTCX`, `runtime.KeepAlive`.
- **Integration role:** Parallel to Netkit attach flow, but for TCX hook family.
- **Risks:** Anchor flags forbidden in raw `Flags`; kernel support required (feature-gated).
- **Study notes:** Compare side-by-side with `netkit.go` to see consistent design pattern for new link types.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/tracepoint.go`
- **Purpose:** Attach tracepoint programs by (`group`, `name`) through perf event creation.
- **Important symbols/config:** `TracepointOptions{Cookie}`, `Tracepoint`.
- **Dependencies:** `tracefs.EventID`, `openTracepointPerfEvent`, shared `attachPerfEvent`.
- **Integration role:** User-facing tracepoint API that reuses common perf attachment backend.
- **Risks:** Strict type check (`ebpf.TracePoint`); cookie support depends on perf-link path availability.
- **Study notes:** This path is simpler than kprobe/uprobe because event ID lookup is deterministic.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/tracing.go`
- **Purpose:** Attach tracing/LSM/extension programs to BTF-identified hooks; handle tracing link vs raw tracepoint fallback.
- **Important symbols/config:** `AttachFreplace`, `AttachTracing`, `AttachLSM`, shared `attachBTFID`, `TracingOptions`, `LSMOptions`, `tracing.Info`.
- **Dependencies:** `btf` lookup (`TypeByName`, `TypeID`), `sys.LinkCreateTracing`, `sys.RawTracepointOpen`, syscall errno checks.
- **Integration role:** Core for fentry/fexit/fmod_ret/tp_btf/LSM and freplace workflows.
- **Risks:** Input contract in `AttachFreplace` (“both or neither” target/name) is easy to misuse; cookie unsupported on raw-tracepoint fallback path.
- **Study notes:** Returned concrete link type may differ (`tracing` vs `rawTracepoint`) based on kernel behavior for same logical attach.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/uprobe.go`
- **Purpose:** Single-symbol uprobe/uretprobe attachment on user executables, including ELF symbol resolution and PMU/tracefs fallback.
- **Important symbols/config:** `Executable`, `OpenExecutable`, symbol cache/load/address resolution, `UprobeOptions`, `Uprobe`/`Uretprobe`.
- **Dependencies:** `debug/elf`, `internal.SafeELFFile`, `tracefs.ProbeArgs`, `pmuProbe`, `tracefsProbe`, optional `haveRefCtrOffsetPMU`.
- **Integration role:** User-space analog of kprobe path with executable-aware symbol translation.
- **Risks:** External/shared-library unresolved symbols may require explicit address; lazy cache state guarded by `sync.Once`; offset semantics changed historically.
- **Study notes:** Understand symbol VA-to-file-offset translation and why undefined symbols map to `ErrNotSupported`.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/uprobe_multi.go`
- **Purpose:** Batch user-space probes (`uprobe_multi`) across many symbols/addresses.
- **Important symbols/config:** `UprobeMultiOptions{Addresses, Offsets, RefCtrOffsets, Cookies, PID}`, `UprobeMulti`, `UretprobeMulti`, helper `addresses`, feature probe `haveBPFLinkUprobeMulti`.
- **Dependencies:** `sys.LinkCreateUprobeMulti`, executable `address()` resolver, unsafe pointer array passing.
- **Integration role:** High-throughput bulk attach path for user probes, including PID-scoped links.
- **Risks:** Array length alignment is strict; mixed symbol/address inputs validated but easy to misconfigure; update unsupported.
- **Study notes:** Kernel capability check intentionally tests invalid path (`"/"`) and interprets errno (`EBADF`) as support signal.

## `sources/virtualization-containers/containerd/vendor/github.com/cilium/ebpf/link/xdp.go`
- **Purpose:** Attach XDP programs to network interfaces through raw link API.
- **Important symbols/config:** `XDPAttachFlags` (`Generic`, `Driver`, `Offload`), `XDPOptions`, `AttachXDP`, `xdpLink.Info`.
- **Dependencies:** `AttachRawLink` with `AttachXDP`, `sys.ObjInfo`.
- **Integration role:** Thin XDP-specific validator plus typed info adapter over generic raw link creation.
- **Risks:** Interface index must be valid (>0); mode flags are caller-controlled and potentially conflicting.
- **Study notes:** Defaults rely on kernel “best effort” mode selection when no explicit mode flag is set.

