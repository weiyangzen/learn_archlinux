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
