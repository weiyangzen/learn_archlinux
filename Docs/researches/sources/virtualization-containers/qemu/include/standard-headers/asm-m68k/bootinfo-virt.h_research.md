# Research: sources/virtualization-containers/qemu/include/standard-headers/asm-m68k/bootinfo-virt.h

Source group: `group-036454-c6fb774a6f5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/standard-headers/asm-m68k/bootinfo-mac.h`

**Purpose**
Defines Macintosh-specific Linux/m68k bootinfo tag IDs and model IDs used in boot records when `BI_MACHTYPE == MACH_MAC`.

**Important symbols / configuration**
- Mac tag namespace (`0x8000+`): `BI_MAC_MODEL`, video tags (`BI_MAC_VADDR`, `BI_MAC_VDEPTH`, `BI_MAC_VROW`, `BI_MAC_VDIM`, `BI_MAC_VLOGICAL`), hardware base/type tags (VIA/SCSI/IDE/Nubus/SCC/ETH/PMU/IOP), etc.
- Large Gestalt model ID table (`MAC_MODEL_*`) for classic 68k Macs.
- `MAC_BOOTI_VERSION` = `MK_BI_VERSION(2, 0)`.

**Dependencies**
- Relies on version macro `MK_BI_VERSION(...)` from `bootinfo.h`.
- Uses Linux UAPI-style constants; comments indicate big-endian payload encoding (`__be32`) expectation for tag values.

**Integration role**
- Consumed by bootloader/kernel bootinfo parser for Mac platform-specific discovery.
- In QEMU’s `standard-headers`, this is part of guest ABI surface synchronization with Linux headers.

**Risks**
- Numeric tag/model constants are ABI-critical; collisions or renumbering would break compatibility.
- Several hardware-profile tags are marked “unused”; downstream code may drift or assume legacy meanings.
- Endianness mismatch in producer/consumer would silently corrupt interpreted values.

**Study notes**
- Read alongside `bootinfo.h` for record format and common tags.
- If tracing boot issues, map `BI_MAC_MODEL` and video tags first; they typically gate early platform init paths.

---

## `sources/virtualization-containers/qemu/include/standard-headers/asm-m68k/bootinfo-virt.h`

**Purpose**
Defines virtual m68k platform-specific bootinfo tags for `MACH_VIRT` environments (notably QEMU virtual hardware layout hints).

**Important symbols / configuration**
- `BI_VIRT_QEMU_VERSION`, `BI_VIRT_GF_PIC_BASE`, `BI_VIRT_GF_RTC_BASE`, `BI_VIRT_GF_TTY_BASE`, `BI_VIRT_VIRTIO_BASE`, `BI_VIRT_CTRL_BASE`.
- Reserved/deprecated slot note: old `0x8006` RNG seed tag is intentionally not reused (replaced by generic `BI_RNG_SEED`).
- `VIRT_BOOTI_VERSION` = `MK_BI_VERSION(2, 0)`.

**Dependencies**
- Depends on `MK_BI_VERSION` and generic record definitions from `bootinfo.h`.
- Semantics imply cooperation with QEMU virtual machine firmware/bootloader that populates these tags.

**Integration role**
- Bridges virtual platform device base-address metadata from bootstrap to Linux/m68k guest kernel.
- Helps keep device discovery deterministic without hardcoding addresses in kernel early boot.

**Risks**
- Base address tags must match emulated machine layout exactly; stale values cause early boot device failures.
- Deprecated-index handling is subtle; accidental reuse of `0x8006` would create ambiguous parsing.
- Minor header hygiene issue: closing comment says `BOOTINFO_MAC_H` instead of `..._VIRT_H` (cosmetic but confusing).

**Study notes**
- Compare with QEMU machine code that emits bootinfo records to verify one-to-one tag production.
- Track migration from legacy virt RNG seed tag to common `BI_RNG_SEED`.

---

## `sources/virtualization-containers/qemu/include/standard-headers/asm-m68k/bootinfo.h`

**Purpose**
Core Linux/m68k bootinfo ABI definition: record format, common tags, machine/CPU/FPU/MMU enums, and interface versioning contract.

**Important symbols / configuration**
- Core structures:
  - `struct bi_record { tag, size, data[] }`
  - `struct mem_info { addr, size }`
  - `struct bootversion { branch, magic, machversions[] }` (`QEMU_PACKED`)
- Generic tags: `BI_LAST`, `BI_MACHTYPE`, `BI_CPUTYPE`, `BI_FPUTYPE`, `BI_MMUTYPE`, `BI_MEMCHUNK`, `BI_RAMDISK`, `BI_COMMAND_LINE`, `BI_RNG_SEED`.
- Platform IDs (`MACH_*`), including `MACH_VIRT`.
- Capability bitmasks for CPU/FPU/MMU (`CPU_*`, `FPU_*`, `MMU_*`) and bit positions (`CPUB_*`, etc.).
- Versioning macros and constants: `BOOTINFOV_MAGIC`, `MK_BI_VERSION`, `BI_VERSION_MAJOR/MINOR`.

**Dependencies**
- Uses fixed-width integer types and `QEMU_PACKED` packing macro (provided by surrounding QEMU header environment).
- Platform-specific headers (`bootinfo-mac.h`, `bootinfo-virt.h`) depend on this file’s versioning and machtype conventions.

**Integration role**
- Canonical contract between bootstrap/firmware and Linux/m68k kernel early boot parser.
- In QEMU, this standard header governs emitted boot metadata compatibility with guest expectations.

**Risks**
- `size` and payload alignment rules are critical; malformed records can break parser walk logic.
- Bitmask assumptions (documented CPU/MMU/FPU equalities) can be invalid if extended carelessly.
- `bi_record.data[0]` flexible-array idiom is legacy style; consumers must avoid unsafe size calculations.
- `BI_RNG_SEED` includes explicit 2-byte length + padded data format; parser/producer mismatch is easy to introduce.

**Study notes**
- Treat this as ABI, not implementation detail: avoid renumbering tags or redefining existing bit meanings.
- For debugging boot failures, validate record chain termination (`BI_LAST`) and per-record `size` first.

