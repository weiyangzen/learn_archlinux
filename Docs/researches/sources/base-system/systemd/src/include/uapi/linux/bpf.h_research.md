# Research: sources/base-system/systemd/src/include/uapi/linux/bpf.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/include/uapi/linux/bpf.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/include/uapi/linux/bpf.h/chunk-ab3d8e372adf-00001-of-00002_research.md` |
| 2 | 262144-285705 | `Docs/researches/chunks/sources/base-system/systemd/src/include/uapi/linux/bpf.h/chunk-ab3d8e372adf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ab3d8e372adf-00001-of-00002`

## `sources/base-system/systemd/src/include/uapi/linux/bpf.h` (chunk 1/2, bytes 0–262144)

### Purpose
This is the Linux UAPI contract for eBPF: instruction encoding, syscall commands, map/program/link types, helper IDs, syscall attribute payloads (`union bpf_attr`), and user-visible context/info structs. It defines the ABI shared by kernel and userspace loaders (`libbpf`, bpftool, runtimes).

### Important symbols and configuration surfaces
- **Instruction/ISA constants**: `BPF_ALU64`, `BPF_JMP32`, `BPF_ATOMIC`, pseudo-source encodings (`BPF_PSEUDO_MAP_FD`, `BPF_PSEUDO_CALL`, etc.), register IDs (`BPF_REG_0..10`), core instruction struct `struct bpf_insn`.
- **Syscall command enum**: `enum bpf_cmd` includes map/program/object/link/token/stat/iterator operations.
- **Type taxonomies**:
  - `enum bpf_map_type`
  - `enum bpf_prog_type`
  - `enum bpf_attach_type`
  - `enum bpf_link_type`
- **Command payload ABI**: large `union bpf_attr` with per-command anonymous structs; fields for BTF, tokens, signatures, map/program/link create/update/query paths.
- **Helper ABI**:
  - giant helper documentation block (RST-oriented comments)
  - helper ID mapping macro `___BPF_FUNC_MAPPER(...)`
  - `enum bpf_func_id` derived from fixed numeric IDs
  - note says helper list is effectively frozen; new extensibility should use kfuncs.
- **Flags and modes**:
  - attach/load/map/test-run/query flags (`BPF_F_*`)
  - helper-specific flags (`BPF_RB_*`, `BPF_F_ADJ_ROOM_*`, `BPF_F_INDEX_MASK`, etc.)
  - explicit deprecations/aliases (e.g., cgroup storage map aliases, timestamp enum aliases).
- **User-visible context/info structs**:
  - packet/socket contexts: `__sk_buff`, `xdp_md`, `sk_msg_md`, `sk_reuseport_md`, `bpf_sock_addr`, `bpf_sock_ops`
  - object info: `bpf_prog_info`, `bpf_map_info`, `bpf_btf_info`, `bpf_link_info`, `bpf_token_info`
  - map value layouts (`bpf_devmap_val`, `bpf_cpumap_val`) and return-action enums (`xdp_action`, `sk_action`, `bpf_ret_code`, `tcx_action_base`).

### Dependencies
- Includes only:
  - `<linux/types.h>`
  - `<linux/bpf_common.h>`
- Semantically depends on many kernel subsystems (cgroups, netfilter, XDP, BTF, tracing, LSM, perf, bpffs), but this file itself is a pure UAPI declaration layer.

### Integration role
- Acts as the **single ABI truth source** for:
  - `bpf()` syscall command numbers and payload layouts
  - verifier-visible program types/attach types
  - userspace<->kernel agreement on helper IDs and flags
  - map/program/link/object introspection structure formats
- Tooling/codegen/documentation consume this header directly (helper docs are structured for extraction).

### Risks / pitfalls
- **ABI fragility**: numeric enums and struct layouts must remain stable; reorder/repurpose breaks userspace.
- **Append-only constraints**: many structs explicitly require new fields at end.
- **Version skew**: userspace built against newer header may use unsupported commands/flags on older kernels.
- **Deprecated aliases**: names remain for compatibility; new code should prefer replacement types/flags.
- **Flag domain confusion**: many `BPF_F_*` names exist across commands/helpers with different semantics.
- **Pointer-size/alignment sensitivity**: `__aligned_u64` and packed unions are critical for cross-arch syscall correctness.
- **Chunk is partial**: ends mid-`struct bpf_sock_ops`; remaining definitions/close guards are in chunk 2.

### Study notes
- Read chunk 2 to complete:
  - trailing context structs and remaining UAPI declarations.
- For understanding evolution:
  - trace additions in `enum bpf_cmd`, `enum bpf_func_id`, and `union bpf_attr` fields across kernel versions.
- For runtime compatibility logic:
  - pair this with feature probing paths (`BPF_OBJ_GET_INFO_BY_FD`, map/prog/link ID queries) rather than compile-time assumptions.

### Chunk 2: `chunk-ab3d8e372adf-00002-of-00002`

### CHUNK Notes: `uapi/linux/bpf.h` (tail section)

**Purpose**
This chunk defines a large set of UAPI-facing BPF contracts near the end of `bpf.h`: callback enums, flags, return codes, and context/state structs used by kernel BPF helpers/program types and by userspace loaders (`libbpf`, tooling). It is ABI-shaping, not algorithmic logic.

**Important symbols/configuration**
- `bpf_sock_ops`-related callback flags and ops:
  - `BPF_SOCK_OPS_*_CB_FLAG`, `BPF_SOCK_OPS_ALL_CB_FLAGS`
  - operation IDs like `BPF_SOCK_OPS_PARSE_HDR_OPT_CB`, `...WRITE_HDR_OPT_CB`, timestamp callbacks
- TCP/BPF socket options and states:
  - `BPF_TCP_*` states
  - sockopt IDs `TCP_BPF_*`, `SK_BPF_*`
- Routing/FIB APIs:
  - `BPF_FIB_LOOKUP_*` flags
  - `BPF_FIB_LKUP_RET_*` results
  - `struct bpf_fib_lookup`, `struct bpf_redir_neigh`
- Flow and parsing metadata:
  - `struct bpf_flow_keys`, `BPF_FLOW_DISSECTOR_F_*`
- BTF/CO-RE relocation contracts:
  - `struct btf_ptr`, `BTF_F_*`
  - `enum bpf_core_relo_kind`, `struct bpf_core_relo`
- Opaque kernel-managed objects exposed for verifier/type layout:
  - `struct bpf_timer`, `bpf_dynptr`, `bpf_list_*`, `bpf_rb_*`, `bpf_refcount`, `bpf_iter_num`
- Newer map/program metadata:
  - `struct bpf_insn_array_value` for `BPF_MAP_TYPE_INSN_ARRAY`

**Dependencies**
- Relies on Linux fixed-width/UAPI types (`__u32`, `__be16`, etc.), networking constants (`AF_INET`, `IPPROTO_*`), and surrounding `bpf.h` declarations/macros (e.g., `__bpf_md_ptr`).
- Semantics depend on kernel verifier/helper implementations outside this header.

**Integration role**
- Shared ABI boundary between kernel and userspace.
- Defines what BPF programs can expect in hook contexts and what loaders/verifier understand for feature negotiation.
- CO-RE relocation enums/structs are key to cross-kernel portability.

**Risks / footguns**
- Enum and struct layout drift can break ABI compatibility; comments indicate append-only expectations.
- Bitflag misuse is easy (`*_MASK`, callback enable flags, lookup flags).
- Context field validity is callback-dependent (e.g., `skb_data` unavailable in some phases).
- Endianness/host-vs-network byte order fields are mixed; mistakes are common in BPF programs.

**Study notes**
- Treat this file as a capability map: map each enum/struct to program type + helper availability.
- For sock_ops header-option flows, trace callback order (`HDR_OPT_LEN` -> `WRITE_HDR_OPT`) and data validity per phase.
- For CO-RE, focus on `bpf_core_relo_kind` meanings and how `access_str_off` encodes field paths.
