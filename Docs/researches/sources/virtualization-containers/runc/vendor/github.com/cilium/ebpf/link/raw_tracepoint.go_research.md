# Research: sources/virtualization-containers/runc/vendor/github.com/cilium/ebpf/link/raw_tracepoint.go

Source group: `group-037088-a288098d22e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `anchor.go`
- **Purpose:** Defines `Anchor`, an abstraction for relative attach/detach positioning in multi-attach hooks (before/after/replace/head/tail).
- **Important symbols/configuration:** `anchorFlags` mask; constructors like `Head`, `Tail`, `BeforeLink`, `ReplaceProgramByID`; internal `anchor{target, position}` with type-switch mapping to kernel flags (`BPF_F_ID`, `BPF_F_LINK_MPROG`, etc.).
- **Dependencies:** `ebpf.Program` / `ebpf.ProgramID`, link `ID`, and low-level flags/errors from `internal/sys`.
- **Integration role:** Consumed by `RawAttachProgram`, `RawDetachProgram`, `AttachTCX`, `AttachNetkit`, and other APIs needing deterministic placement.
- **Risks:** `target` held as `any`; invalid runtime type returns error only at attach time. Nil pointer targets in interface paths can still become runtime panics depending on method calls.
- **Study notes:** Flag composition is central: “ID vs FD” and “program vs link” semantics are encoded entirely in `anchor()` return values.

## `cgroup.go`
- **Purpose:** Attaches cgroup programs with automatic fallback: preferred `bpf_link` path, legacy `BPF_PROG_ATTACH` fallback when unsupported.
- **Important symbols/configuration:** `CgroupOptions`, fallback flags (`flagAllowMulti`, `flagAllowOverride`, `flagReplace`), `progAttachCgroup` stateful link wrapper supporting `Update`.
- **Dependencies:** `os.File` cgroup fd, `RawAttachProgram`/`RawDetachProgram`, feature probe `haveProgAttachReplace`, and `AttachRawLink`.
- **Integration role:** Provides stable high-level cgroup attachment API while hiding kernel capability differences.
- **Risks:** Legacy fallback links can’t be pinned/info’d; update semantics differ by kernel (atomic replace in multi mode requires newer kernels).
- **Study notes:** Resource ownership is deliberate: cgroup fd and cloned program fd are retained to support later replacement and safe close behavior.

## `doc.go`
- **Purpose:** Package doc stub for `link`.
- **Important symbols/configuration:** Single package comment.
- **Dependencies:** None beyond Go doc tooling.
- **Integration role:** Entry-point documentation for generated docs.
- **Risks:** None.
- **Study notes:** Minimal file; behavior is defined entirely elsewhere.

## `iter.go`
- **Purpose:** Attaches and opens BPF iterators (`bpf_iter`) via link + iterator instance fd.
- **Important symbols/configuration:** `IterOptions{Program, Map}`, `AttachIter`, `Iter.Open`, `bpfIterLinkInfoMap` union shim.
- **Dependencies:** `sys.LinkCreateIter`, `sys.IterCreate`, `unsafe` for kernel attr pointers.
- **Integration role:** Implements iterator-style link type and bridges link creation with read-triggered execution (`io.ReadCloser`).
- **Risks:** Requires valid program/map fds and kernel iterator support; pointer-based attr encoding is brittle if struct layout changes.
- **Study notes:** Two-step lifecycle: create persistent link first, then open per-read iterator instances.

## `kprobe.go`
- **Purpose:** Implements single kprobe/kretprobe attachment with PMU-first strategy and tracefs fallback.
- **Important symbols/configuration:** `KprobeOptions` (`Cookie`, `Offset`, `RetprobeMaxActive`, `TraceFSPrefix`), `kprobe`, `pmuProbe`, `tracefsProbe`, symbol validator.
- **Dependencies:** `tracefs`, perf syscalls (`PerfEventOpen`), platform syscall prefix helper (`linux.PlatformPrefix`), and shared perf-link attach path.
- **Integration role:** Core kernel-symbol probe API used by end users; abstracts many kernel/version quirks.
- **Risks:** Kernel error-code variance (`EINVAL`/`ENOENT`/`EILSEQ`) can complicate debugging; tracefs fallback creates ephemeral trace events requiring cleanup.
- **Study notes:** PMU path is preferred for scoped/per-process semantics; tracefs path exists for portability and older/missing PMU capabilities.

## `kprobe_multi.go`
- **Purpose:** Batch-attaches one program to multiple kernel functions (entry or return) in a single syscall.
- **Important symbols/configuration:** `KprobeMultiOptions` (`Symbols`, `Addresses`, `Cookies`, `Session`), `KprobeMulti`, `KretprobeMulti`, `kprobeMultiLink.Info`.
- **Dependencies:** `sys.LinkCreateKprobeMulti`, feature probes `haveBPFLinkKprobeMulti` and `haveBPFLinkKprobeSession`.
- **Integration role:** High-scale alternative to repeated single kprobe attaches; exposes link metadata (`count/flags/missed`).
- **Risks:** Strict input exclusivity/length matching; `EINVAL` may mean either unsupported feature or bad attach symbol/type.
- **Study notes:** Session mode targets newer kernels and dual entry/return behavior via specialized attach type.

## `link.go`
- **Purpose:** Defines core `Link` interface, raw link implementation, pin/unpin/load/wrap helpers, metadata structs, and iterator over kernel links.
- **Important symbols/configuration:** `Link`, `RawLink`, `AttachRawLink`, `LoadPinnedLink`, `wrapRawLink`, `Info` + type-specific accessors, `Iterator`.
- **Dependencies:** `internal/sys` object APIs, `ebpf` program IDs, BTF type IDs, feature probe `haveBPFLink`.
- **Integration role:** Central plumbing used by all specialized link files; polymorphic wrapper decides concrete type by kernel-reported link type.
- **Risks:** Many call sites assume non-nil program pointers before `FD()` usage; iterator is race-prone by nature (IDs can disappear between get-next and load).
- **Study notes:** `wrapRawLink` is key for ergonomic API surface: raw fd becomes rich typed link object automatically.

## `netfilter.go`
- **Purpose:** Attaches `ebpf.Netfilter` programs to netfilter hooks via dedicated link-create syscall.
- **Important symbols/configuration:** `NetfilterOptions` (`ProtocolFamily`, `HookNumber`, `Priority`, `Flags`, `NetfilterFlags`), `NetfilterIPDefrag`.
- **Dependencies:** `sys.LinkCreateNetfilter`, link info via `sys.NetfilterLinkInfo`.
- **Integration role:** Specialized attach path for netfilter program type with hook-level configuration.
- **Risks:** Update unsupported; caller must supply correct hook/protocol/priority semantics or attach fails.
- **Study notes:** Validates program type strictly before syscall.

## `netkit.go`
- **Purpose:** Attaches programs using NETKIT link type with optional anchor-based relative placement.
- **Important symbols/configuration:** `NetkitOptions` (`Interface`, `Attach`, `Anchor`, `ExpectedRevision`, `Flags`), `AttachNetkit`.
- **Dependencies:** `sys.LinkCreateNetkit`, shared anchor machinery, feature probe `haveNetkit`.
- **Integration role:** Mirrors TCX-style attach semantics but for NETKIT-specific kernel path.
- **Risks:** Disallows direct anchor-related flag bits in `Flags`; unsupported kernels fail through probe path.
- **Study notes:** Uses `runtime.KeepAlive` for `Program` and `Anchor` to avoid GC timing issues around syscall pointer use.

## `netns.go`
- **Purpose:** Attaches supported program types to a network namespace link.
- **Important symbols/configuration:** `NetNsLink`, `AttachNetNs`, program-type-to-attach-type mapping (`FlowDissector`, `SkLookup` only).
- **Dependencies:** Generic `AttachRawLink`, info path via `sys.NetNsLinkInfo`.
- **Integration role:** Thin adapter enforcing allowed program types for netns attach.
- **Risks:** Unsupported program types fail early; relies on caller-provided namespace fd correctness.
- **Study notes:** Minimal wrapper with strong type gating.

## `perf_event.go`
- **Purpose:** Implements perf-event-backed link lifecycle, including link-based attach (new kernels) and ioctl fallback (older kernels).
- **Important symbols/configuration:** `perfEvent`, `PerfEvent` interface, `perfEventLink`, `perfEventIoctl`, `attachPerfEvent`, `openTracepointPerfEvent`, `haveBPFLinkPerfEvent`.
- **Dependencies:** `unix` perf ioctl/open APIs, `tracefs.Event`, `sys.LinkCreatePerfEvent`.
- **Integration role:** Shared attach backend for tracepoint/kprobe/uprobe paths; encapsulates dual kernel API behavior.
- **Risks:** ioctl path cannot pin/update/info; mixed ownership between link fd and perf-event fd requires strict close ordering.
- **Study notes:** Feature-gated branch is critical: cookie support only on bpf-link path.

## `program.go`
- **Purpose:** Low-level wrappers for `BPF_PROG_ATTACH` and `BPF_PROG_DETACH`.
- **Important symbols/configuration:** `RawAttachProgramOptions`, `RawDetachProgramOptions`, anchor integration, `ExpectedRevision`, old-kernel replace compatibility (`ReplaceBpfFd`).
- **Dependencies:** `sys.ProgAttach`/`sys.ProgDetach`, `haveProgAttach`, shared anchor constants/logic.
- **Integration role:** Used by fallback attachment implementations and direct advanced consumers.
- **Risks:** Direct flag misuse blocked only for known anchor bits; callers still responsible for attach-type/target correctness.
- **Study notes:** The `Anchor` path abstracts nuanced kernel fields (`RelativeFdOrId` vs `ReplaceBpfFd`) in one place.

## `query.go`
- **Purpose:** Wraps `BPF_PROG_QUERY` to list attached programs and optional link IDs/revision.
- **Important symbols/configuration:** `QueryOptions`, `QueryResult`, `AttachedProgram`, two-phase query pattern (count first, then arrays).
- **Dependencies:** `sys.ProgQuery`, pointer marshalling via `unsafe`.
- **Integration role:** Read-side introspection API for multi-attach states.
- **Risks:** TOCTOU between first and second query; `attr.Count` may change mid-query (handled but still non-atomic snapshot).
- **Study notes:** `Revision != 0` is used as capability signal for link-ID support.

## `raw_tracepoint.go`
- **Purpose:** Attaches raw tracepoint programs, with compatibility handling for pre-`bpf_link` kernels.
- **Important symbols/configuration:** `AttachRawTracepoint`, `simpleRawTracepoint` (non-pinnable fallback), `rawTracepoint`.
- **Dependencies:** `sys.RawTracepointOpen`, feature probe `haveBPFLink`.
- **Integration role:** Raw tracepoint entrypoint that normalizes legacy fd-only behavior into `Link` interface variants.
- **Risks:** Fallback link lacks pin/update/info support; program type must be raw-tracepoint variants.
- **Study notes:** The same syscall can yield either true link semantics or legacy semantics depending on kernel generation.

## `socket_filter.go`
- **Purpose:** Attaches/detaches classic socket filter BPF programs via socket options.
- **Important symbols/configuration:** `AttachSocketFilter`, `DetachSocketFilter` using `SO_ATTACH_BPF` / `SO_DETACH_BPF`.
- **Dependencies:** `syscall.Conn` control path, `internal/unix.SetsockoptInt`.
- **Integration role:** Non-link attach API for socket filters (outside `bpf_link` model).
- **Risks:** No `Link` object/lifecycle abstraction; caller must manage socket lifetime and attachment state manually.
- **Study notes:** Uses `SyscallConn.Control` to safely operate on runtime-managed fds.

## `syscalls.go`
- **Purpose:** Declares link type constants and feature probes for key kernel capabilities (`bpf_link`, `prog_attach`, `tcx`, `netkit`, etc.).
- **Important symbols/configuration:** `Type` aliases/constants and probe vars (`haveProgAttach`, `haveBPFLink`, `haveTCX`, `haveNetkit`, etc.) with minimum-version annotations.
- **Dependencies:** `internal.NewFeatureTest`, tiny throwaway programs (`ebpf.NewProgram`), syscall behavior checks via expected errno.
- **Integration role:** Capability-detection backbone used across package to return consistent `ErrNotSupported`.
- **Risks:** Probe heuristics depend on stable errno ordering/validation behavior in kernel syscall handlers.
- **Study notes:** Probes intentionally use invalid fds/ifindex to distinguish “feature exists” from “operation valid.”

## `tcx.go`
- **Purpose:** Attaches TCX programs to interfaces, with optional anchor and revision checks.
- **Important symbols/configuration:** `TCXOptions`, `AttachTCX`, `tcxLink.Info`.
- **Dependencies:** `sys.LinkCreateTcx`, anchor machinery, feature probe `haveTCX`.
- **Integration role:** Interface-level attach API similar in structure to Netkit/XDP but for TCX hooks.
- **Risks:** Anchor-related flags forbidden in raw `Flags`; unsupported kernels surface through feature probe fallback.
- **Study notes:** KeepAlive usage mirrors netkit path for syscall safety.

## `tracepoint.go`
- **Purpose:** Attaches `TracePoint` programs to static kernel tracepoints (`group/name`).
- **Important symbols/configuration:** `TracepointOptions.Cookie`, `Tracepoint`, validation of non-empty group/name and correct program type.
- **Dependencies:** `tracefs.EventID`, `openTracepointPerfEvent`, shared `attachPerfEvent`.
- **Integration role:** High-level static tracepoint entrypoint layered on perf-event backend.
- **Risks:** Cookie support depends on perf-link capability; missing tracepoint names fail at `tracefs.EventID`.
- **Study notes:** This path uses static tracepoint IDs, unlike dynamic kprobe/uprobe event creation.

## `tracing.go`
- **Purpose:** Implements tracing/LSM/freplace attach flows, including BTF-ID link creation and raw tracepoint fallback.
- **Important symbols/configuration:** `AttachFreplace`, `AttachTracing`, `AttachLSM`, shared `attachBTFID`, `TracingOptions`, `LSMOptions`.
- **Dependencies:** `btf` lookup/type ID resolution, `sys.LinkCreateTracing`, `sys.RawTracepointOpen`, errno handling (`EINVAL`, `ENOTSUPP`).
- **Integration role:** Covers modern BTF-driven attach families and extension replacement workflows.
- **Risks:** Attach-type mismatches are common failure mode; fallback to raw tracepoint loses cookie support.
- **Study notes:** Freplace can resolve target at load-time or link-time; API enforces “both name and target or neither.”

## `uprobe.go`
- **Purpose:** Supports uprobe/uretprobe attachment on executables with ELF symbol resolution and PMU/tracefs fallback.
- **Important symbols/configuration:** `Executable`, symbol cache + lazy load, `UprobeOptions` (`Address`, `Offset`, `PID`, `RefCtrOffset`, `Cookie`, `TraceFSPrefix`), `ErrNoSymbol`.
- **Dependencies:** ELF parsing (`debug/elf` + `internal.SafeELFFile`), tracefs probe args, shared `pmuProbe`/`tracefsProbe` and perf attach path.
- **Integration role:** User-space counterpart to kprobes; maps symbol names to file offsets and attaches per-process or system-wide.
- **Risks:** External/library-call symbols may resolve to 0 and are explicitly unsupported unless manual address provided; symbol tables can be absent/incomplete.
- **Study notes:** Address derivation adjusts VA to file offset via executable load segments; cache is one-time loaded and reused.

## `uprobe_multi.go`
- **Purpose:** Batch-attaches uprobes/uretprobes to multiple offsets in one link.
- **Important symbols/configuration:** `UprobeMultiOptions` (`Addresses`, `Offsets`, `RefCtrOffsets`, `Cookies`, `PID`), `UprobeMulti`/`UretprobeMulti`, address normalization helper.
- **Dependencies:** `sys.LinkCreateUprobeMulti`, feature probe `haveBPFLinkUprobeMulti`, `Executable.address`.
- **Integration role:** High-throughput multi-uprobe attach path for modern kernels.
- **Risks:** Strict slice length constraints; `EINVAL` is overloaded (bad pid/symbol/attach-type), making diagnosis less precise.
- **Study notes:** Symbol and raw-address workflows are unified by resolving final offset array before syscall.

## `xdp.go`
- **Purpose:** Attaches XDP programs to interface hooks using generic raw-link creation.
- **Important symbols/configuration:** `XDPAttachFlags` (`Generic`, `Driver`, `Offload`), `XDPOptions`, `AttachXDP`, `xdpLink.Info`.
- **Dependencies:** `AttachRawLink` with `AttachXDP`, `sys.XDPLinkInfo`.
- **Integration role:** Simple high-level XDP attach wrapper with mode flags and interface validation.
- **Risks:** Requires valid ifindex and program type; conflicting/unsupported mode flags rely on kernel-side rejection.
- **Study notes:** No custom fallback path here; behavior is inherited from generic raw-link and kernel support for XDP link type.

