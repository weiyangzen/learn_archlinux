# Research: sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/raw_tracepoint.go

Source group: `group-033068-2247bfe528d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/anchor.go`
- **Purpose:** Defines `Anchor`, an abstraction for relative attach/detach position when a hook supports multiple attached programs/links.
- **Important symbols/config:** `anchorFlags` mask (`REPLACE/BEFORE/AFTER/ID/LINK_MPROG`), `Head()`/`Tail()`, `Before*`/`After*`/`Replace*` helpers for link/program by FD or ID, internal `anchor{target, position}` resolver.
- **Dependencies:** `ebpf.Program`, package `link.ID`, kernel flag constants from `internal/sys`.
- **Integration role:** Used by attach APIs (`RawAttachProgram`, `AttachTCX`, `AttachNetkit`, etc.) to convert high-level positioning into syscall fields (`RelativeFdOrId`, flags).
- **Risks:** Runtime type-switch on `target any` means invalid target types fail late (`invalid target %T`); closed FDs return `sys.ErrClosedFd`.
- **Study notes:** `BPF_F_LINK_MPROG` flips interpretation from “program reference” to “link reference”; `Head/Tail` are flag-only anchors with `fdOrID=0`.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/cgroup.go`
- **Purpose:** Attaches BPF programs to cgroup hooks, preferring `bpf_link` and falling back to legacy `BPF_PROG_ATTACH`.
- **Important symbols/config:** `CgroupOptions`; legacy flags `flagAllowOverride`, `flagAllowMulti`, `flagReplace`; fallback order in `AttachCgroup`: `newLinkCgroup` → multi-mode attach → override-mode attach.
- **Dependencies:** `os.File` cgroup FD lifecycle, `RawAttachProgram`/`RawDetachProgram`, feature probe `haveProgAttachReplace`.
- **Integration role:** Bridges modern link lifecycle with compatibility path (`progAttachCgroup`) that emulates update/close semantics when links unsupported.
- **Risks:** Legacy path can’t pin/unpin/info (`ErrNotSupported`); update semantics differ by kernel capability (atomic replace only with multi+5.5+).
- **Study notes:** Program is cloned before storing in `progAttachCgroup` to decouple caller-managed program lifetime.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/doc.go`
- **Purpose:** Package-level doc stub for `link`.
- **Important symbols/config:** None beyond package declaration.
- **Dependencies:** None.
- **Integration role:** Declares package intent: attaching eBPF programs to kernel hooks.
- **Risks:** None.
- **Study notes:** Useful as API-entry breadcrumb only.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/iter.go`
- **Purpose:** Supports `bpf_iter` link creation and opening iterator instances as readers.
- **Important symbols/config:** `IterOptions{Program, Map}`, `AttachIter`, `Iter.Open()`, `bpfIterLinkInfoMap`.
- **Dependencies:** `sys.LinkCreateIter`, `sys.IterCreate`, `ebpf.AttachTraceIter`.
- **Integration role:** Provides typed wrapper over iterator link + runtime reader creation.
- **Risks:** No explicit nil-check for `opts.Program` (caller misuse can panic); map/program closed-FD checks are explicit.
- **Study notes:** `Open()` creates fresh iterator FD each time; reading triggers BPF execution.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/kprobe.go`
- **Purpose:** Implements single-symbol `Kprobe`/`Kretprobe` attach with PMU-first, tracefs fallback strategy.
- **Important symbols/config:** `KprobeOptions` (`Cookie`, `Offset`, `RetprobeMaxActive`, `TraceFSPrefix`), `isValidKprobeSymbol`, `kprobe`, `pmuProbe`, `tracefsProbe`.
- **Dependencies:** `tracefs`, `linux.PlatformPrefix`, perf syscalls (`unix.PerfEventOpen`), `attachPerfEvent`.
- **Integration role:** Central probe path reused by tracing features needing perf-event-backed hooks.
- **Risks:** Kernel-version-specific errno behavior handled heuristically (`EINVAL` vs `ENOENT`, dotted symbols, `EILSEQ`, `ENOTSUPP`); portability depends on PMU/tracefs availability.
- **Study notes:** Automatically retries with arch syscall prefix (e.g., `__x64_`) to improve syscall symbol portability.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/kprobe_multi.go`
- **Purpose:** Multi-attach kprobe/kretprobe via one link syscall (Linux 5.18+), including session mode.
- **Important symbols/config:** `KprobeMultiOptions` (`Symbols`, `Addresses`, `Cookies`, `Session`), `kprobeMulti`, `haveBPFLinkKprobeMulti`, `haveBPFLinkKprobeSession`.
- **Dependencies:** `sys.LinkCreateKprobeMulti`, attach-type constants (`BPF_TRACE_KPROBE_MULTI`, `...SESSION`), feature tests using minimal probe programs.
- **Integration role:** High-scale alternative to many `Kprobe()` calls; exposes link info via `KprobeMultiInfo`.
- **Risks:** Strict mutually-exclusive/length validation; `EINVAL` can mean unsupported kernel or bad attach-type/symbol.
- **Study notes:** `Update` is unsupported; intended lifecycle is create/close (or pin/unpin via raw link behavior).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/link.go`
- **Purpose:** Core link abstraction/lifecycle: `Link` interface, `RawLink`, typed wrapping, metadata (`Info`), and kernel link iteration.
- **Important symbols/config:** `Link` methods (`Update/Pin/Unpin/Close/Info`), `RawLinkOptions`, `AttachRawLink`, `wrapRawLink`, `Iterator`.
- **Dependencies:** `sys` link/probe object APIs, `ebpf`, `btf`, per-type wrappers in package.
- **Integration role:** Foundation every specific attach path builds on; unifies link lifecycle and pinning semantics.
- **Risks:** Some methods assume non-nil program pointers (caller contract); `wrapRawLink` relies on runtime-reported `info.Type` for downcasting.
- **Study notes:** `Iterator.Next()` handles races where IDs disappear between `get_next_id` and `get_fd_by_id` by continuing.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/netfilter.go`
- **Purpose:** Attaches netfilter-type BPF program as a link.
- **Important symbols/config:** `NetfilterOptions` (`ProtocolFamily`, `HookNumber`, `Priority`, `Flags`, `NetfilterFlags`), `AttachNetfilter`, `NetfilterIPDefrag`.
- **Dependencies:** `sys.LinkCreateNetfilter`, `sys.ObjInfo`.
- **Integration role:** Adds dedicated wrapper for `BPF_LINK_TYPE_NETFILTER`.
- **Risks:** `Update` unsupported; correctness depends on matching program type (`ebpf.Netfilter`) and hook parameters.
- **Study notes:** Info exposes pf/hook/priority/flags for runtime introspection.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/netkit.go`
- **Purpose:** Attaches sched-cls style programs to Netkit hooks with anchor-based relative placement.
- **Important symbols/config:** `NetkitOptions` (`Interface`, `Attach`, `Anchor`, `ExpectedRevision`, `Flags`), disallow direct anchor bits in `Flags`.
- **Dependencies:** `sys.LinkCreateNetkit`, anchor resolution from `anchor.go`, feature probe `haveNetkit`.
- **Integration role:** Netkit-specific variant of TCX-style attach semantics.
- **Risks:** Missing explicit nil-check for `Program`; feature-gated by kernel support (6.7+ probe).
- **Study notes:** Uses `runtime.KeepAlive` to guard GC-sensitive pointer/FD lifetimes during syscall boundary.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/netns.go`
- **Purpose:** Attaches programs to network namespace hooks.
- **Important symbols/config:** `AttachNetNs` maps program type to attach type (`FlowDissector`→`AttachFlowDissector`, `SkLookup`→`AttachSkLookup`); `NetNsLink.Info`.
- **Dependencies:** `AttachRawLink`, `sys.ObjInfo`.
- **Integration role:** Small typed adapter over generic raw link create.
- **Risks:** Only two program types supported; others return immediate error.
- **Study notes:** Clean example of type-driven attach-type selection.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/perf_event.go`
- **Purpose:** Shared perf-event attachment/lifecycle layer for tracepoint/kprobe/uprobe families, with link-vs-ioctl attach fallback.
- **Important symbols/config:** `perfEvent`, `PerfEvent` interface, `perfEventLink`, `perfEventIoctl`, `attachPerfEvent`, `haveBPFLinkPerfEvent`.
- **Dependencies:** `unix` perf ioctls/open, `sys.LinkCreatePerfEvent`, `tracefs` events, `internal.NewFeatureTest`.
- **Integration role:** Critical glue between event creation (`kprobe/uprobe/tracepoint`) and program attach semantics.
- **Risks:** Fallback ioctl path has limited capabilities (no pin/update/info); cookie unsupported there; close ordering matters.
- **Study notes:** Finalizer on `perfEvent` enforces fd-close before optional tracefs-event cleanup.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/program.go`
- **Purpose:** Low-level wrappers for `BPF_PROG_ATTACH` and `BPF_PROG_DETACH`.
- **Important symbols/config:** `RawAttachProgramOptions`/`RawDetachProgramOptions`, anchor translation behavior, `ExpectedRevision`.
- **Dependencies:** `sys.ProgAttach`/`sys.ProgDetach`, feature probe `haveProgAttach`, anchor helpers.
- **Integration role:** Compatibility path when `bpf_link` isn’t used/available; used by cgroup legacy flow and direct users.
- **Risks:** Caller can pass conflicting flags unless validated (anchor bits are blocked); nil program pointers not guarded before `FD()` call.
- **Study notes:** Special-case for pure `REPLACE`: sets `ReplaceBpfFd` for old-kernel compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/query.go`
- **Purpose:** Wraps `BPF_PROG_QUERY` to list attached programs and optional link IDs/revision.
- **Important symbols/config:** `QueryOptions`, `QueryResult{Programs, Revision}`, `AttachedProgram.LinkID()`, two-pass query pattern.
- **Dependencies:** `sys.ProgQuery`, attach types from `ebpf`.
- **Integration role:** Introspection API for multi-attach points and link-aware management tools.
- **Risks:** Racy by design between count-query and data-query; code handles by trusting returned `attr.Count` on second call.
- **Study notes:** `Revision != 0` is used as capability signal for link-ID reporting.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/raw_tracepoint.go`
- **Purpose:** Attaches raw tracepoint programs; supports old kernels where returned FD isn’t a pinnable `bpf_link`.
- **Important symbols/config:** `AttachRawTracepoint`, `simpleRawTracepoint` fallback, `rawTracepoint` wrapper.
- **Dependencies:** `sys.RawTracepointOpen`, `haveBPFLink`.
- **Integration role:** Handles one attach family with kernel-era compatibility split.
- **Risks:** Limited operations in fallback (`Pin/Update/Info` unsupported).
- **Study notes:** Program type must be `RawTracepoint` or `RawTracepointWritable`.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/socket_filter.go`
- **Purpose:** Socket-level attach/detach for classic `SO_ATTACH_BPF` / `SO_DETACH_BPF`.
- **Important symbols/config:** `AttachSocketFilter`, `DetachSocketFilter`.
- **Dependencies:** `syscall.Conn`, `SyscallConn.Control`, `unix.SetsockoptInt`.
- **Integration role:** Not a `Link` object path; direct socket option integration.
- **Risks:** Caller must ensure socket/program type compatibility; errors can come from control callback or syscall wrapper.
- **Study notes:** Lightweight imperative API versus persistent link abstraction.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/syscalls.go`
- **Purpose:** Declares link-type constants and kernel feature probes used across package.
- **Important symbols/config:** link `Type` aliases/constants, probes: `haveProgAttach`, `haveProgAttachReplace`, `haveBPFLink`, `haveProgQuery`, `haveTCX`, `haveNetkit`.
- **Dependencies:** `internal.NewFeatureTest`, synthetic `ebpf.ProgramSpec`, syscall error pattern checks (`EBADF/EINVAL/ENODEV/...`).
- **Integration role:** Central capability gating and error normalization.
- **Risks:** Feature probes infer support from expected errno ordering; kernel behavior drift could affect detection.
- **Study notes:** Minimum kernel versions are documented in probe registrations (`"4.10"`, `"5.7"`, `"6.6"`, etc.).

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/tcx.go`
- **Purpose:** Attaches programs to TCX hooks with optional anchor and revision checks.
- **Important symbols/config:** `TCXOptions`, `AttachTCX`, `tcxLink.Info`, anchor-flag exclusion in `Flags`.
- **Dependencies:** `sys.LinkCreateTcx`, `haveTCX`, shared anchor mechanics.
- **Integration role:** TC ingress/egress attach path parallel to Netkit/XDP-style link creation.
- **Risks:** Nil `Program` not prevalidated; kernel support required (feature-gated).
- **Study notes:** `ExpectedRevision` enables optimistic concurrency on mutable attach lists.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/tracepoint.go`
- **Purpose:** Attaches `TracePoint` programs by `group/name` via tracepoint perf event.
- **Important symbols/config:** `TracepointOptions.Cookie`, `Tracepoint(...)`.
- **Dependencies:** `tracefs.EventID`, `openTracepointPerfEvent`, `attachPerfEvent`.
- **Integration role:** High-level ergonomic API for static kernel tracepoints.
- **Risks:** Strict input validation (empty names, wrong prog type); cookie requires modern perf-link path.
- **Study notes:** Returns a `Link` that may also satisfy `PerfEvent` for FD access.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/tracing.go`
- **Purpose:** Handles BTF-based tracing links (fentry/fexit/fmod_ret/tp_btf), LSM attach, and freplace.
- **Important symbols/config:** `AttachFreplace`, `AttachTracing`, `AttachLSM`, `attachBTFID`, `TracingOptions`, `LSMOptions`.
- **Dependencies:** `btf` lookup (`TypeByName`, `TypeID`), `sys.LinkCreateTracing`, `sys.RawTracepointOpen`.
- **Integration role:** Core API for modern BTF-driven attachment styles.
- **Risks:** Mixed fallback behavior by attach type; cookie unavailable on raw-tracepoint fallback; attach-type validation strict.
- **Study notes:** `AttachTraceRawTp` may yield a `RawTracepointType` link even for tracing programs, so wrapper type is selected dynamically.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/uprobe.go`
- **Purpose:** Attaches uprobes/uretprobes to executable symbols with ELF symbol resolution and PMU/tracefs fallback.
- **Important symbols/config:** `Executable`, `OpenExecutable`, symbol cache (`cachedAddresses`), `UprobeOptions` (`Address`, `Offset`, `PID`, `RefCtrOffset`, `Cookie`, `TraceFSPrefix`), `ErrNoSymbol`.
- **Dependencies:** `debug/elf`, `internal.SafeELFFile`, shared `pmuProbe/tracefsProbe/attachPerfEvent`.
- **Integration role:** Userspace-probe counterpart to kprobe APIs.
- **Risks:** External/shared-library call symbols with resolved address `0` are unsupported unless caller provides explicit `Address`; PMU ref-counter feature-gated.
- **Study notes:** Symbol cache is lazily populated once (`sync.Once`) and merges regular + dynamic symbol tables.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/uprobe_multi.go`
- **Purpose:** Multi-uprobe attach API (entry/return) for many offsets in one link.
- **Important symbols/config:** `UprobeMultiOptions` (`Addresses`, `Offsets`, `RefCtrOffsets`, `Cookies`, `PID`), `addresses(...)` resolver/validator, feature probe `haveBPFLinkUprobeMulti`.
- **Dependencies:** `sys.LinkCreateUprobeMulti`, `Executable.address`.
- **Integration role:** Scalable uprobe attach path analogous to `kprobe_multi`.
- **Risks:** Array length constraints are strict; `EINVAL` is overloaded (invalid PID, missing symbol, wrong attach type).
- **Study notes:** Supports symbol-based and address-based input; internally normalizes to absolute offsets array.

## `sources/virtualization-containers/moby/vendor/github.com/cilium/ebpf/link/xdp.go`
- **Purpose:** Attaches XDP programs to interface hooks using raw link creation.
- **Important symbols/config:** `XDPAttachFlags` (`Generic/Driver/Offload`), `XDPOptions`, `AttachXDP`, `xdpLink.Info`.
- **Dependencies:** `AttachRawLink`, `sys.ObjInfo`.
- **Integration role:** Thin typed wrapper for `AttachXDP` semantics over generic link API.
- **Risks:** Requires correct program type (`ebpf.XDP`) and valid ifindex (`>=1`); update semantics rely on underlying `RawLink`.
- **Study notes:** Mode flags are mutually exclusive by convention; code does not enforce exclusivity beyond caller discipline.

