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
