# Research: sources/multimedia/v4l-utils/include/linux/bpf.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/v4l-utils/include/linux/bpf.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/v4l-utils/include/linux/bpf.h/chunk-6b956b31a270-00001-of-00002_research.md` |
| 2 | 262144-285705 | `Docs/researches/chunks/sources/multimedia/v4l-utils/include/linux/bpf.h/chunk-6b956b31a270-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6b956b31a270-00001-of-00002`

### `sources/multimedia/v4l-utils/include/linux/bpf.h` (CHUNK `chunk-6b956b31a270-00001-of-00002`)

- **Purpose**
Defines the user-kernel ABI surface for eBPF: instruction encoding, syscall commands, map/program/link types, helper IDs, flags, context structs, and introspection structs. This is effectively a UAPI contract copy used by userspace components.

- **Dependencies**
Includes:
`<linux/types.h>`, `<linux/bpf_common.h>`.
Relies heavily on fixed-width types (`__u32`, `__aligned_u64`, etc.) and strict layout/alignment rules for syscall ABI compatibility.

- **Important symbols/configuration**
`struct bpf_insn`: canonical eBPF instruction layout.
`enum bpf_cmd`: `bpf()` syscall subcommands (`BPF_MAP_CREATE`, `BPF_PROG_LOAD`, `BPF_LINK_CREATE`, `BPF_TOKEN_CREATE`, etc.).
`enum bpf_map_type`, `enum bpf_prog_type`, `enum bpf_attach_type`, `enum bpf_link_type`: major feature taxonomy.
`union bpf_attr`: command-specific syscall payload; central ABI struct with many command overlays.
`___BPF_FUNC_MAPPER` + `enum bpf_func_id`: stable helper ID mapping (`BPF_FUNC_*` numeric IDs in call imm field).
Large set of `BPF_F_*` flags for load/create/query/helper behavior (alignment, sleepable, token_fd, redirect, ringbuf wakeups, etc.).
User-visible context/data structs: `__sk_buff`, `xdp_md`, `bpf_sock`, `bpf_sock_ops`, `sk_msg_md`, `sk_reuseport_md`, `bpf_tunnel_key`, `bpf_xfrm_state`.
Info structs for introspection APIs: `bpf_prog_info`, `bpf_map_info`, `bpf_link_info`, `bpf_btf_info`, `bpf_token_info`.
Inline documentation block for syscall semantics and helper behavior (constraints, return codes, program-type restrictions).

- **Integration role**
Acts as the compatibility boundary between userspace tooling/libraries and kernel eBPF subsystem. Any userspace code that loads programs, creates maps, attaches links, or interprets BPF metadata depends on these definitions matching the running kernel ABI expectations.

- **Risks / gotchas**
Kernel-version skew: enums/flags/fields evolve; older kernels may reject newer commands/flags/types.
ABI layout sensitivity: packed unions, bitfields, endianness annotations, and 64-bit alignment are critical.
Deprecated aliases remain present (`BPF_MAP_TYPE_CGROUP_STORAGE` aliasing deprecated values), easy to misuse.
Helper availability is conditional by program type and kernel config; docs list many `CONFIG_*` prerequisites.
Comment notes helper list is “effectively frozen”; new functionality tends to move to kfuncs.
This chunk ends mid-structure (`struct bpf_sock_ops`), so full field set/closing definitions are not visible yet.

- **Study notes**
Treat this file as normative ABI, not implementation logic.
When debugging loader failures, cross-check: `bpf_cmd` + matching `bpf_attr` overlay + relevant `BPF_F_*` bits.
For helper-call issues, verify `BPF_FUNC_*` ID, allowed program type, and required map/context types.
Pay special attention to “new fields only added at end” comments on user-visible structs; they explain forward/backward compatibility assumptions.

### Chunk 2: `chunk-6b956b31a270-00002-of-00002`

### `sources/multimedia/v4l-utils/include/linux/bpf.h` (chunk `6b956b31a270-00002-of-00002`)

**Purpose**
- Defines UAPI-facing BPF types/constants for advanced runtime hooks, especially TCP sock_ops, routing/FIB lookup helpers, flow dissection, CO-RE relocation metadata, timer/kfunc flags, and opaque kernel-managed BPF object wrappers.
- This chunk is heavily ABI contract material: struct layouts, enum numeric values, and flag bitmasks that userspace loaders/libbpf and kernel verifier/runtime must agree on.

**Important symbols and configuration**
- TCP sock_ops callback control:
  - `BPF_SOCK_OPS_*_CB_FLAG` and `BPF_SOCK_OPS_ALL_CB_FLAGS` define which socket lifecycle/events trigger BPF callbacks.
  - `BPF_SOCK_OPS_*` operator enum defines callback op codes (connect/established/state/rtt/retrans/RTO/header-option/timestamping/sendmsg).
  - Header option path is explicitly split into parse/len/write phases: `BPF_SOCK_OPS_PARSE_HDR_OPT_CB`, `BPF_SOCK_OPS_HDR_OPT_LEN_CB`, `BPF_SOCK_OPS_WRITE_HDR_OPT_CB`.
- TCP/BPF sockopt interface constants:
  - `TCP_BPF_*` options (initial cwnd, RTO min, SYN copy variants, callback flags, bypass prot mem).
  - `BPF_WRITE_HDR_*` args for SYNACK/syncookie/current-MSS contexts.
- Network lookup/dissector APIs:
  - `bpf_fib_lookup` struct + `BPF_FIB_LOOKUP_*` flags + `BPF_FIB_LKUP_RET_*` return codes.
  - `bpf_redir_neigh`, MTU-check enums (`bpf_check_mtu_flags`, `bpf_check_mtu_ret`).
  - `bpf_flow_keys` and dissector flags (`BPF_FLOW_DISSECTOR_F_*`).
- Metadata and introspection:
  - `bpf_func_info`, `bpf_line_info`, macros `BPF_LINE_INFO_LINE_NUM/COL`.
  - `btf_ptr` + `BTF_F_*` print flags.
  - CO-RE relocation ABI: `enum bpf_core_relo_kind`, `struct bpf_core_relo`.
- Opaque/aligned kernel object wrappers exposed to BPF C:
  - `bpf_timer`, `bpf_task_work`, `bpf_wq`, `bpf_dynptr`, list/rbtree/refcount wrappers, iterator state (`bpf_iter_num`), `bpf_insn_array_value`.

**Dependencies and coupling**
- Depends on kernel UAPI fixed-width types/macros (`__u32`, `__be16`, `__attribute__((aligned))`, `AF_INET/AF_INET6` assumptions).
- Coupled to kernel TCP state machine and netstack internals:
  - Explicit note that BPF TCP states must match kernel TCP states (build-time checks mentioned in comments).
- CO-RE pieces are coupled to Clang/LLVM emission and libbpf relocation handling.
- Many structures are designed for helper APIs (`bpf_load_hdr_opt`, `bpf_store_hdr_opt`, `bpf_reserve_hdr_opt`, fib helpers, BTF snprintf helpers).

**Integration role**
- Serves as shared contract layer between:
  - BPF program source (C definitions),
  - userspace loaders/tooling (libbpf/bpftool-like consumers),
  - kernel verifier/runtime helper implementations.
- Enables policy/control injection at TCP lifecycle, packet header option handling, routing decisions, observability, and typed runtime introspection.

**Risks and sharp edges**
- ABI fragility:
  - Reordering/changing enum values or struct fields breaks userspace/kernel compatibility.
  - Comments repeatedly imply append-only evolution for enums.
- Context-sensitive field validity:
  - `skb_data`/`skb_tcp_flags` availability differs by callback op; misuse can cause invalid assumptions in programs.
- Network byte order vs host order hazards:
  - Mixed fields in `bpf_sk_lookup`, `bpf_fib_lookup`, `bpf_flow_keys` require strict handling.
- Opaque structs:
  - Not for direct field access; treating them as concrete layouts outside helper/kfunc contracts is unsafe.
- CO-RE relocation complexity:
  - Incorrect `access_str_off`/type assumptions can silently produce wrong field access on target kernels.

**Study notes**
- For learning, group this chunk into 4 themes:
  - Sock_ops callback model (event matrix + header-option workflow).
  - Routing/dissector helper data paths (`bpf_fib_lookup`, flow keys).
  - BTF/CO-RE debug and relocation metadata (`btf_ptr`, `bpf_core_relo`).
  - Newer BPF object abstractions (timer/workqueue/dynptr/container primitives).
- Track append-only and alignment rules as first-class constraints; this header is primarily an ABI definition, not algorithmic logic.
