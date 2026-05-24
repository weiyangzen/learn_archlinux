# Research: sources/virtualization-containers/qemu/include/standard-headers/asm-x86/setup_data.h

Source group: `group-036456-725cb99c8bef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/standard-headers/asm-x86/bootparam.h`

**Purpose**
Defines x86 Linux boot protocol flag constants used in boot parameter parsing (ramdisk behavior, loader flags, extended loader flags).

**Important symbols / configuration**
- Ramdisk flags: `RAMDISK_IMAGE_START_MASK`, `RAMDISK_PROMPT_FLAG`, `RAMDISK_LOAD_FLAG`.
- `loadflags` bits: `LOADED_HIGH`, `KASLR_FLAG`, `QUIET_FLAG`, `KEEP_SEGMENTS`, `CAN_USE_HEAP`.
- `xloadflags` bits for kernel/boot capabilities:
  - 64-bit kernel and >4G load support: `XLF_KERNEL_64`, `XLF_CAN_BE_LOADED_ABOVE_4G`
  - EFI handover/kexec: `XLF_EFI_HANDOVER_32`, `XLF_EFI_HANDOVER_64`, `XLF_EFI_KEXEC`
  - Paging/memory features: `XLF_5LEVEL`, `XLF_5LEVEL_ENABLED`, `XLF_MEM_ENCRYPTION`.

**Dependencies**
- Includes `standard-headers/asm-x86/setup_data.h` (ties bootparam definitions to setup-data ABI family).

**Integration role**
- Shared ABI header mirrored from Linux syscall-visible definitions; consumed by bootloader/kernel-interfacing code in QEMU and related tooling.
- Primarily used to interpret/set boot protocol bits safely across components.

**Risks**
- Bit mismatches against kernel version can cause incorrect boot capability negotiation.
- Flags are bit-level ABI: accidental redefinition or width/sign mistakes can break guest boot paths subtly.

**Study notes**
- Map each `xloadflags` bit to where QEMU populates/reads boot params.
- Verify handling differences between BIOS vs EFI paths, especially handover and 5-level paging.

---

### `sources/virtualization-containers/qemu/include/standard-headers/asm-x86/kvm_para.h`

**Purpose**
Defines KVM paravirtualization ABI for x86 guests: CPUID leaves, feature bits, MSRs, and shared structs for steal time, async page faults, MMU ops, PV EOI, and migration control.

**Important symbols / configuration**
- Hypervisor identification:
  - `KVM_CPUID_SIGNATURE` and string `KVM_SIGNATURE`.
  - `KVM_CPUID_FEATURES` feature bitmap indices (`KVM_FEATURE_*`).
- Time/paravirt MSRs:
  - Legacy `MSR_KVM_WALL_CLOCK`, `MSR_KVM_SYSTEM_TIME`.
  - New MSR range `0x4b564d00..ff` (`MSR_KVM_*_NEW`, steal time, async PF, PV EOI, migration).
- Core structs:
  - `struct kvm_steal_time`, `struct kvm_clock_pairing`.
  - MMU op payloads (`kvm_mmu_op_*`).
  - APF data (`kvm_vcpu_pv_apf_data`).
- Control bits/macros:
  - Async PF flags (`KVM_ASYNC_PF_*`), migration ready bit (`KVM_MIGRATION_READY`),
  - PV EOI mask/enable bits,
  - GPA range mapping flags (`KVM_MAP_GPA_RANGE_*`).

**Dependencies**
- Includes `standard-headers/linux/types.h` for fixed-width integer types.
- Uses `__GENMASK(7, 0)` for vector mask (requires macro availability from included header stack).

**Integration role**
- Contract between KVM host and guest kernel/userspace vCPU setup.
- QEMU/KVM userspace must expose compatible CPUID/MSR behavior and memory layout for guest paravirt features.

**Risks**
- ABI fragility: struct packing/alignment or field-size drift breaks guest-host communication.
- Feature-bit gating errors can trigger unsupported MSR usage or incorrect PV path activation.
- Deprecated vs new MSR path confusion (`0x11/0x12` vs `*_NEW`) can regress timekeeping compatibility.

**Study notes**
- Trace feature check flow: CPUID bit -> guest enables feature -> MSR/struct usage.
- Verify alignment constraints (`KVM_STEAL_ALIGNMENT_BITS`) and reserved-bit masks in any writers.
- Cross-check migration/APF behavior with actual KVM version support matrix.

---

### `sources/virtualization-containers/qemu/include/standard-headers/asm-x86/setup_data.h`

**Purpose**
Defines extensible x86 boot setup-data ABI nodes and typed payload structures passed from bootloader/hypervisor to kernel.

**Important symbols / configuration**
- Setup types: `SETUP_*` (`E820_EXT`, `DTB`, `EFI`, `JAILHOUSE`, `CC_BLOB`, `IMA`, `RNG_SEED`, `KEXEC_KHO`).
- Indirection/type flags: `SETUP_INDIRECT`, `SETUP_TYPE_MAX`.
- Core containers:
  - `struct setup_data` linked-list node (`next/type/len/data[]`).
  - `struct setup_indirect` for out-of-line payload reference.
- Payload ABIs:
  - `boot_e820_entry` memory map entry.
  - `jailhouse_setup_data` (versioned platform info).
  - `ima_setup_data` (kexec IMA buffer pointer/size).
  - `kho_data` (kexec handover metadata locations).

**Dependencies**
- Includes `standard-headers/linux/types.h` (non-assembler path).
- Uses `QEMU_PACKED` on ABI structs (packing macro defined elsewhere in QEMU headers).

**Integration role**
- Shared kernel boot protocol surface used by QEMU/bootloaders to pass variable platform metadata.
- Supports forward extensibility via typed linked nodes and `SETUP_INDIRECT`.

**Risks**
- Incorrect `len/type` or linked-list traversal can corrupt setup parsing at early boot.
- Packing/endianness assumptions are critical; ABI structs must match kernel expectations exactly.
- New type introduction requires coordinated kernel + producer support.

**Study notes**
- Follow where QEMU builds the setup_data chain and validates type bounds (`SETUP_TYPE_MAX`).
- Check which setup types are actively emitted in this tree vs only declared for compatibility.

