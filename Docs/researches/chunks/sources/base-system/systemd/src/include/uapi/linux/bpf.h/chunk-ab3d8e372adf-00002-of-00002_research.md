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
