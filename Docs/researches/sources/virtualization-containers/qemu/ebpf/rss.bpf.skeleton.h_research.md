# Research: sources/virtualization-containers/qemu/ebpf/rss.bpf.skeleton.h

Source group: `group-036190-9dc55cafd2de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/ebpf/ebpf.c`
- **Purpose:** In-memory registry for embedded eBPF ELF blobs, plus QMP exposure (`qmp_request_ebpf`) as base64.
- **Important symbols/config:** `ElfBinaryDataEntry`, global `ebpf_elf_obj_list` (`QSLIST`), `ebpf_register_binary_data`, `ebpf_find_binary_by_id`, `qmp_request_ebpf`.
- **Dependencies:** QEMU list macros (`qemu/queue.h`), QAPI error/reporting, generated QMP command/types (`qapi-commands-ebpf.h`), GLib alloc/base64 helpers.
- **Integration role:** Bridge between statically embedded BPF objects (registered at startup) and management-plane retrieval via QMP using `EbpfProgramID`.
- **Risks:** No duplicate-ID handling; latest registration wins by list order. No explicit teardown of registry allocations. Assumes caller passes valid `size_t *sz`.
- **Study notes:** `qmp_request_ebpf` returns only encoded object bytes, not metadata/versioning; consumers must know compatible IDs out-of-band.

## FILE: `sources/virtualization-containers/qemu/ebpf/ebpf.h`
- **Purpose:** Public interface for eBPF blob registration/lookup and constructor macro helper.
- **Important symbols/config:** `ebpf_register_binary_data`, `ebpf_find_binary_by_id`, macro `ebpf_binary_init(id, fn)`.
- **Dependencies:** `struct Error` ABI from QEMU error API.
- **Integration role:** Lets each eBPF feature self-register ELF bytes at process init time via `__attribute__((constructor))`.
- **Risks:** Constructor-based init can obscure ordering/debug flow; duplicate IDs are not prevented here either.
- **Study notes:** `fn` must return stable pointer + length for process lifetime (typically static bytes from generated skeleton header).

## FILE: `sources/virtualization-containers/qemu/ebpf/ebpf_rss-stub.c`
- **Purpose:** Non-libbpf fallback implementation when eBPF support is not compiled.
- **Important symbols/config:** Stubbed `ebpf_rss_*` API; `ebpf_rss_load`/`ebpf_rss_load_fds` set explicit error; `ebpf_rss_set_all` hard-aborts.
- **Dependencies:** `ebpf_rss.h`, QEMU error helpers.
- **Integration role:** Keeps call sites linkable across build variants while making unsupported behavior explicit.
- **Risks:** `ebpf_rss_set_all` uses `abort()` instead of graceful error, so misuse in disabled builds is fatal.
- **Study notes:** `ebpf_rss_is_loaded` always false; `init/unload` are no-ops.

## FILE: `sources/virtualization-containers/qemu/ebpf/ebpf_rss.c`
- **Purpose:** Main RSS eBPF lifecycle: load program/maps, mmap map storage, push runtime RSS config/key/table, unload resources.
- **Important symbols/config:** `EBPFRSSContext` state transitions; `ebpf_rss_mmap/munmap`; `ebpf_rss_load`; `ebpf_rss_load_fds`; `ebpf_rss_set_all`; `ebpf_binary_init(EBPF_PROGRAM_ID_RSS, rss_bpf__elf_bytes)`.
- **Dependencies:** libbpf (`bpf/libbpf.h`, `bpf/bpf.h`), generated skeleton (`rss.bpf.skeleton.h`), virtio-net constants (`VIRTIO_NET_RSS_MAX_TABLE_LEN` / key size), QEMU tracing, QAPI eBPF ID enum.
- **Integration role:** Supports two paths: self-load embedded object (`rss_bpf__open/load`) or accept pre-opened FDs from external manager. Exposes map memory so userspace can update RSS state without repeated `bpf_map_update_elem`.
- **Risks:** Unaligned casts/writes (`(uint16_t *)cursor`, `(uint32_t *)toe`) can be architecture/UB-sensitive. `ebpf_rss_set_data` trace argument naming appears mismatched with call ordering (pointer labels may mislead debugging). External-FD unload path closes FDs owned by caller context by design; ownership expectations must stay clear.
- **Study notes:** Indirection table writes use 8-byte stride per entry, implying map value slots are 8 bytes even though queue IDs are 16-bit. `g_assert(!ebpf_rss_is_loaded(ctx))` makes load sequencing strict in debug builds.

## FILE: `sources/virtualization-containers/qemu/ebpf/ebpf_rss.h`
- **Purpose:** Public API and data contracts for RSS eBPF support.
- **Important symbols/config:** `EBPFRSSContext`, packed `EBPFRSSConfig`, `EBPF_RSS_MAX_FDS`, lifecycle/config function prototypes.
- **Dependencies:** QEMU `Error` type.
- **Integration role:** Shared contract for both real and stub implementations; consumed by virtio-net-side RSS control flow.
- **Risks:** Packed config struct is ABI-sensitive; any field/layout drift must stay synchronized with kernel BPF program expectations.
- **Study notes:** Context stores both object handle and raw FDs, enabling dual ownership model (QEMU-loaded vs externally supplied).

## FILE: `sources/virtualization-containers/qemu/ebpf/meson.build`
- **Purpose:** Build-time feature switch for eBPF support.
- **Important symbols/config:** `system_ss.add(when: libbpf, if_true: files('ebpf.c', 'ebpf_rss.c'), if_false: files('ebpf_rss-stub.c'))`.
- **Dependencies:** Meson option/probe result `libbpf`.
- **Integration role:** Controls whether full RSS + QMP eBPF object export exists, or only unsupported stubs.
- **Risks:** Feature asymmetry across builds can change runtime/API behavior sharply; testing should cover both variants.
- **Study notes:** `ebpf.c` is only in `if_true`, so binary-object registry/QMP handler presence is tied to libbpf-enabled builds.

## FILE: `sources/virtualization-containers/qemu/ebpf/rss.bpf.skeleton.h`
- **Purpose:** Autogenerated libbpf skeleton wrapping compiled `rss.bpf` ELF blob.
- **Important symbols/config:** `struct rss_bpf`; map handles `tap_rss_map_configurations`, `tap_rss_map_toeplitz_key`, `tap_rss_map_indirection_table`; program `tun_rss_steering_prog`; helpers `rss_bpf__open/load/attach/destroy/elf_bytes`.
- **Dependencies:** libbpf skeleton APIs (`bpf_object__*`, `bpf_*_skeleton`), libc alloc/free.
- **Integration role:** Single source of embedded eBPF bytes and typed object/map/program access used by `ebpf_rss.c`; also feeds QMP blob export via `rss_bpf__elf_bytes`.
- **Risks:** Generated binary header is large and opaque for review; must be regenerated when BPF source/toolchain changes. Debug/path strings embedded in ELF can leak build-path details.
- **Study notes:** `rss_bpf__create_skeleton` hardcodes map/program counts and names; these must stay in sync with userspace assumptions in `ebpf_rss.c`.

## FILE: `sources/virtualization-containers/qemu/ebpf/trace-events`
- **Purpose:** Declares tracepoints for RSS eBPF load/mmap/config/unload/error paths.
- **Important symbols/config:** `ebpf_rss_load`, `ebpf_rss_open_error`, `ebpf_rss_load_error`, `ebpf_rss_mmap`, `ebpf_rss_mmap_error`, `ebpf_rss_set_data`, `ebpf_rss_unload`.
- **Dependencies:** QEMU trace generation pipeline (`tracetool`, backend selection).
- **Integration role:** Runtime observability for diagnosing BPF object loading and map-mapping/config issues.
- **Risks:** Argument labels in `ebpf_rss_set_data` may not reflect actual pointer semantics passed by caller, reducing trace clarity.
- **Study notes:** Event coverage is concentrated on lifecycle operations, not per-packet BPF behavior.

## FILE: `sources/virtualization-containers/qemu/ebpf/trace.h`
- **Purpose:** Local trace include shim for this directory.
- **Important symbols/config:** `#include "trace/trace-ebpf.h"`.
- **Dependencies:** Generated trace header from `trace-events`.
- **Integration role:** Keeps source files using `trace_ebpf_*` helpers decoupled from generated header path details.
- **Risks:** Build breaks if trace generation step or event naming drifts.
- **Study notes:** Standard QEMU pattern: per-subdir `trace.h` wrapping generated trace namespace.

