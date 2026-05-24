# Research: sources/virtualization-containers/qemu/include/hw/xtensa/xtensa-isa.h

Source group: `group-036437-a379cc744000`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/xtensa/mx_pic.h`

**Purpose**
- Declares the public interface for an Xtensa MX interrupt controller (`XtensaMxPic`) in QEMU.
- Provides lifecycle hooks (init/reset), CPU wiring, and external interrupt line access.

**Important symbols / configuration**
- `struct XtensaMxPic` (opaque): hides implementation details from users of the header.
- `xtensa_mx_pic_init(unsigned n_extint)`: creates/configures PIC with `n_extint` external interrupt inputs.
- `xtensa_mx_pic_reset(void *opaque)`: reset callback-style API; likely used by QEMU reset framework.
- `xtensa_mx_pic_register_cpu(XtensaMxPic *mx, qemu_irq *irq, qemu_irq runstall)`: attaches a CPU interrupt sink and runstall line; returns a `MemoryRegion *` (MMIO/control region).
- `xtensa_mx_pic_get_extints(XtensaMxPic *mx)`: returns array/pointer of IRQ sources for devices to drive.

**Dependencies**
- Includes `system/memory.h` for `MemoryRegion`.
- Uses QEMU core types `qemu_irq` (defined elsewhere in QEMU IRQ infrastructure).

**Integration role**
- Bridge between Xtensa CPU model(s) and board/peripheral interrupt producers.
- Central point for mapping external interrupt sources into CPU-visible interrupt behavior plus optional runstall control.
- Likely instantiated by Xtensa machine code during SoC bring-up.

**Risks / gotchas**
- `n_extint` mismatch with board wiring can silently break interrupt routing.
- `qemu_irq *` returned/accepted APIs imply ordering/index discipline; callers must match expected line numbering.
- Opaque type hides invariants; misuse can only be detected at runtime.

**Study notes**
- Follow call sites of `xtensa_mx_pic_register_cpu` and `xtensa_mx_pic_get_extints` to document exact IRQ index semantics.
- Inspect implementation source to confirm ownership/lifetime of returned `MemoryRegion *` and extint array.

---

### `sources/virtualization-containers/qemu/include/hw/xtensa/xtensa-isa.h`

**Purpose**
- Defines a large C API for configurable Xtensa ISA description/inspection, including instruction decode/encode and metadata queries.
- Acts as an abstraction layer over Xtensa ISA internals via opaque handles and integer IDs.

**Important symbols / configuration**
- Versioning: `XTENSA_ISA_VERSION 7000`.
- Core opaque handle: `xtensa_isa`.
- Entity IDs: `xtensa_opcode`, `xtensa_format`, `xtensa_regfile`, `xtensa_state`, `xtensa_sysreg`, `xtensa_interface`, `xtensa_funcUnit`.
- Sentinel: `XTENSA_UNDEFINED (-1)`.
- Status enum: `xtensa_isa_status` with granular error classes (bad format/opcode/operand/etc., OOM, internal error, bad value).
- Instruction buffer model:
  - `xtensa_insnbuf_word` / `xtensa_insnbuf`.
  - alloc/free, size query, raw-bytes conversion (`to_chars`/`from_chars`).
- ISA lifecycle:
  - `xtensa_isa_init(void *xtensa_modules, ...)`
  - `xtensa_isa_free(...)`
- Rich query groups:
  - ISA totals/max lengths/pipeline stages.
  - Format decode/encode and slot extraction.
  - Opcode lookup/classification and functional-unit usage.
  - Operand field/semantic encode-decode, register/immediate traits, PC-relative relocation helpers.
  - State/interface/sysreg/regfile/functional-unit lookup and metadata.

**Dependencies**
- Requires fixed-width integer types (`uint32_t`) from prior includes in compile unit.
- Exposes pure C ABI (`extern "C"` guards) for C++ consumers.
- Depends conceptually on an Xtensa module dataset passed to `xtensa_isa_init`.

**Integration role**
- Foundational API likely used by disassembler/assembler paths, translator/JIT decode logic, and architecture introspection tooling in QEMU Xtensa support.
- Decouples consumers from hardcoded instruction tables, enabling configurable Xtensa variants.

**Risks / gotchas**
- API is low-level and stateful; most functions return sentinel/error codes that callers must check consistently.
- `to_chars`/`from_chars` behavior around `num_chars == 0` can read/write past intended bounds if caller is careless.
- Many IDs are instance-local integers; persisting them across different `xtensa_isa` instances is unsafe.
- Operand visibility/implicitness and reloc semantics are nuanced; incorrect assumptions can produce subtly wrong disassembly/encoding.
- API uses mutable internal error buffer (`xtensa_isa_error_msg`), so message lifetime is short and non-thread-safe unless externally synchronized.

**Study notes**
- Build a minimal decode/encode walkthrough using the documented sequence (`format_decode` → slots → opcode/operands) to validate understanding.
- Map which QEMU Xtensa components consume this API (decoder, translator, gdb stubs, disassembly paths).
- Document thread-safety assumptions by checking implementation of global/internal buffers and per-handle state.

