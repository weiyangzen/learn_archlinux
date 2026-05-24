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
