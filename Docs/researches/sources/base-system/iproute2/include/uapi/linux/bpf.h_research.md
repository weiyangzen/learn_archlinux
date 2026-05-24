# Research: sources/base-system/iproute2/include/uapi/linux/bpf.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/iproute2/include/uapi/linux/bpf.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/iproute2/include/uapi/linux/bpf.h/chunk-e90acfc5c018-00001-of-00002_research.md` |
| 2 | 262144-285705 | `Docs/researches/chunks/sources/base-system/iproute2/include/uapi/linux/bpf.h/chunk-e90acfc5c018-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e90acfc5c018-00001-of-00002`

## Chunk Notes: `sources/base-system/iproute2/include/uapi/linux/bpf.h` (bytes 0–262144)

### Purpose
Defines the **user-kernel ABI** for eBPF in Linux UAPI: instruction encoding pieces, syscall commands, map/program/link/attach type enums, syscall attribute payloads, helper IDs, helper flags, and user-visible context/info structs. This is foundational for loaders (e.g., iproute2/libbpf) and kernel `bpf()` syscall interop.

### Important symbols and configuration surface
- Instruction/ISA constants: `BPF_JMP32`, `BPF_ALU64`, `BPF_DW`, `BPF_ATOMIC`, `BPF_CALL`, `BPF_EXIT`, pseudo source regs (`BPF_PSEUDO_*`).
- Core ABI structs:
  - `struct bpf_insn` (eBPF instruction format)
  - `union bpf_attr` (payload for all `bpf()` commands; many anonymous command-specific layouts)
  - User context structs (`__sk_buff`, `xdp_md`, `sk_msg_md`, `sk_reuseport_md`, `bpf_sock_addr`, `bpf_sock_ops`)
  - Object info structs (`bpf_prog_info`, `bpf_map_info`, `bpf_btf_info`, `bpf_link_info`, `bpf_token_info`)
- Command/type enums:
  - `enum bpf_cmd`, `bpf_map_type`, `bpf_prog_type`, `bpf_attach_type`, `bpf_link_type`
- Helper syscall/VM mapping:
  - `___BPF_FUNC_MAPPER(...)` and `enum bpf_func_id` define stable helper IDs used via `BPF_CALL imm`.
- Flag families:
  - Load/map/create/query/test/link flags (`BPF_F_*`)
  - Helper-specific flags (`BPF_F_*`, `BPF_RB_*`, etc.)
- Compatibility/deprecation markers:
  - Aliased/deprecated map types (`*_DEPRECATED`)
  - Explicit note that helper list is effectively frozen; prefer kfuncs for new kernel functionality.

### Dependencies
- Includes `linux/types.h`, `linux/bpf_common.h`.
- Depends on kernel feature configs for availability/behavior of many helpers/hooks (examples in comments: `CONFIG_CGROUP_BPF`, `CONFIG_NET`, `CONFIG_BPF_LIRC_MODE2`, `CONFIG_XFRM`, etc.).
- Consumers depend on exact struct layout/alignment (`__attribute__((aligned(8)))`, `__aligned_u64`, bitfields, network-vs-host byte order notes).

### Integration role
- Acts as the canonical contract between:
  - userspace loaders/tooling (iproute2/libbpf/bpftool/custom loaders)
  - kernel verifier, JIT, helper dispatch, and object management
- Encodes forward-compatible extension strategy: add enum values/fields at tail, preserve existing numeric IDs/layout.

### Risks / gotchas
- **ABI fragility if misused**: wrong field sizes/alignment/endianness in `bpf_attr` or context structs can break syscall interaction.
- **Version skew**: userspace built against newer `bpf.h` may target commands/helpers/types unsupported by running kernel.
- **Deprecated aliases** can hide semantic drift.
- **Flag misuse** across command families is easy; similarly named flags are context-specific.
- Comments include test-only/undefined behavior flags (`BPF_F_TEST_*`) that should not be used in production logic.

### Study notes
- Treat this file as an ABI spec, not just constants.
- Focus first on:
  1. `enum bpf_cmd` + matching `union bpf_attr` branch
  2. `enum bpf_func_id` + helper flag groups
  3. context structs used by your target program type (XDP/TC/cgroup/tracing)
- This chunk ends mid-`struct bpf_sock_ops`; remaining fields and later definitions are in the next chunk.

### Chunk 2: `chunk-e90acfc5c018-00002-of-00002`

## Source Note: `sources/base-system/iproute2/include/uapi/linux/bpf.h` (chunk `00002/00002`)

### Purpose
This tail section defines a large part of the **BPF UAPI ABI surface** for networking, tracing, CO-RE relocation, and newer BPF runtime objects. It is mostly enum/struct contracts that user space and kernel must interpret identically.

### Important symbols and configuration
- **`bpf_sock_ops` ecosystem**
  - Callback flag bits: `BPF_SOCK_OPS_*_CB_FLAG`, aggregate `BPF_SOCK_OPS_ALL_CB_FLAGS`.
  - Operator IDs: `BPF_SOCK_OPS_*` (e.g., `PARSE_HDR_OPT_CB`, `HDR_OPT_LEN_CB`, `WRITE_HDR_OPT_CB`, timestamp callbacks).
  - Socket/TCP tuning sockopts: `TCP_BPF_*`, `SK_BPF_*`.
  - Key behavior notes encoded in comments: availability of `skb_data`, `skb_tcp_flags`, and helper expectations (`bpf_reserve_hdr_opt`, `bpf_store_hdr_opt`, `bpf_load_hdr_opt`).

- **TCP/BPF state and control enums**
  - `BPF_TCP_*` state values mirror kernel TCP states.
  - `BPF_WRITE_HDR_*` values describe special header-write contexts (MSS sizing, SYNACK cookie path).

- **Routing/forwarding interfaces**
  - FIB lookup flags/returns: `BPF_FIB_LOOKUP_*`, `BPF_FIB_LKUP_RET_*`.
  - Data structs: `struct bpf_fib_lookup`, `struct bpf_redir_neigh`.
  - MTU APIs: `bpf_check_mtu_flags`, `bpf_check_mtu_ret`.

- **Flow dissection and tracing**
  - `BPF_FLOW_DISSECTOR_F_*`, `struct bpf_flow_keys`.
  - `struct bpf_raw_tracepoint_args`, `enum bpf_task_fd_type`.

- **BTF / CO-RE metadata**
  - `struct btf_ptr`, flags `BTF_F_*` for `bpf_snprintf_btf`.
  - CO-RE relocation kinds `enum bpf_core_relo_kind`.
  - Relocation payload `struct bpf_core_relo`.

- **Opaque runtime object carriers**
  - `struct bpf_timer`, `bpf_task_work`, `bpf_wq`, `bpf_dynptr`, list/rbtree/refcount wrappers.
  - These are intentionally opaque ABI placeholders with strict alignment.

- **Instruction-array map value contract**
  - `struct bpf_insn_array_value` for `BPF_MAP_TYPE_INSN_ARRAY`, including verifier-populated `xlated_off`/`jitted_off`.

### Dependencies
- Relies on kernel UAPI scalar and endian types (`__u*`, `__s*`, `__be*`) and pointer wrapper macros like `__bpf_md_ptr`.
- Semantics depend on kernel subsystems: TCP stack, routing/FIB, tracing, verifier/JIT, BTF/CO-RE pipeline (Clang → libbpf → kernel).
- Many constants are consumed by user-space loaders/tools; ABI compatibility is critical.

### Integration role
- Serves as the **shared contract boundary** between BPF programs/loaders and kernel behavior.
- In iproute2 context, this header enables user-space tooling to compile against correct numeric IDs/layouts for BPF program setup, sockops control, and introspection features.

### Risks and sharp edges
- **ABI fragility:** struct packing/alignment (`packed`, `aligned`) and enum values must stay stable.
- **Append-only expectations:** several enums explicitly require adding entries only at the end.
- **Context-sensitive validity:** fields like `skb_data` are not always usable (depends on callback op).
- **Endianness/byte-order hazards:** multiple fields are network byte order (`__be16/__be32`).
- **Opaque structs misuse:** treating opaque carriers as concrete layouts would break across kernels.
- **CO-RE mismatch risk:** incorrect `access_str_off`/type assumptions can cause relocation failures.

### Study notes
- Read this section as grouped UAPI domains: `sock_ops`, FIB/MTU, flow dissector, BTF/CO-RE, opaque runtime objects.
- Comments are part of the contract; many behavioral guarantees are documented only there.
- For compatibility analysis, track:
  - enum growth patterns,
  - struct field order/alignment,
  - callback-specific field validity constraints.
