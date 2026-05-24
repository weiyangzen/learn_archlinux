# Research: sources/virtualization-containers/qemu/include/hw/uefi/var-service-edk2.h

Source group: `group-036426-10bfc236ade6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/uefi/hardware-info.h`
- **Purpose:** Defines a small typed record format for passing host/QEMU hardware metadata into UEFI firmware (notably OVMF-side consumers).
- **Important symbols/configuration:** `HARDWARE_INFO_TYPE` (`HostBridge`, `QemuUefiVars`), `HARDWARE_INFO_HEADER` (`type` + `size` framing), `HARDWARE_INFO_SIMPLE_DEVICE` (`mmio_address`), `hardware_info_register(...)` producer API.
- **Dependencies:** Uses fixed-width integer types and expects matching parser logic on firmware side (`HardwareInfoLib` mentioned in comment).
- **Integration role:** Acts as the contract boundary between QEMU device/platform code and UEFI firmware discovery logic.
- **Risks:** ABI fragility if enum values/struct layout diverge from firmware expectations; `size` misuse can cause parse errors; union-based type field requires consistent endian/width assumptions.
- **Study notes:** Trace all callers of `hardware_info_register` and firmware-side consumers to verify exact record packing/order and supported `type` values.

### `sources/virtualization-containers/qemu/include/hw/uefi/var-service-api.h`
- **Purpose:** Defines the MMIO/sysbus register protocol for the virtual `uefi-vars` device used for guest↔host variable service communication.
- **Important symbols/configuration:** Device types (`TYPE_UEFI_VARS_X64`, `TYPE_UEFI_VARS_SYSBUS`), FDT identifiers (`UEFI_VARS_FDT_*`), register map (`UEFI_VARS_REG_*`), command codes (`RESET`, `DMA_MM`, `PIO_MM`, `PIO_ZERO_OFFSET`), status codes, `UEFI_VARS_FLAG_USE_PIO`, `UEFI_VARS_MAGIC_VALUE`.
- **Dependencies:** Consumed by QEMU device implementation and guest/firmware driver that speaks this register ABI; FDT constants tie into machine/device-tree generation.
- **Integration role:** Canonical hardware interface for transporting variable-service payloads via DMA or PIO.
- **Risks:** Register offset/width mismatches are high-impact; command/status namespace is compact and easy to misuse; transport mode switching (`USE_PIO`) can introduce subtle state bugs.
- **Study notes:** Confirm read/write semantics per register and command sequencing in implementation; verify guest driver and device use identical endianness and buffer-size validation rules.

### `sources/virtualization-containers/qemu/include/hw/uefi/var-service-edk2.h`
- **Purpose:** Mirrors edk2/MM variable-service data structures/constants so QEMU can parse/build firmware-compatible payloads.
- **Important symbols/configuration:** EFI status encodings (`ENCODE_ERROR`, `EFI_*`), variable attribute flags, boot/security mode constants, `mm_header`, `mm_variable*` request bodies, variable policy command/entry structs, authentication structs (`efi_time`, `efi_siglist`, `variable_auth_2`), protocol function IDs (`SMM_VARIABLE_FUNCTION_*`).
- **Dependencies:** Includes `qemu/uuid.h`; depends on exact binary compatibility with 64-bit edk2 (`UINTN` mapped to `uint64_t`); uses `QEMU_PACKED` for wire layout.
- **Integration role:** Shared schema layer used by var-service core/auth/policy paths to interoperate with edk2 SMM/MM interfaces.
- **Risks:** Struct packing/alignment drift can silently corrupt protocol parsing; 64-bit assumption limits compatibility expectations; stale copied constants vs upstream edk2 changes can break interoperability.
- **Study notes:** Compare these definitions against current edk2 headers used by target firmware builds; pay special attention to packed structs and variable-length tail fields.

### `sources/virtualization-containers/qemu/include/hw/uefi/var-service.h`
- **Purpose:** Central internal header for the `uefi-vars` device state, in-memory models (variables/policies/signatures), and cross-module function contracts.
- **Important symbols/configuration:**  
  `MAX_BUFFER_SIZE`; core structs `uefi_variable`, `uefi_var_policy`, `uefi_vars_state`; boot-phase flags (`end_of_dxe`, `ready_to_boot`, `exit_boot_service`); storage accounting (`max_storage`, `used_storage`); config/runtime options (`jsonfile`, `force_secure_boot`, `disable_custom_mode`, `use_pio`, `pcapfile`); exported GUID constants; module APIs for core/json/vars/auth/pkcs7/siglist/policy/pcap.
- **Dependencies:** Pulls in QEMU UUID/queue/memory APIs and edk2 schema header; heavily uses `QTAILQ`; depends on VMState migration descriptors.
- **Integration role:** Orchestrates the full variable-service subsystem: transport handling, variable persistence, auth/policy enforcement, boot-event transitions, and observability (pcap/tracing).
- **Risks:** Large shared state surface increases coupling; many raw pointers and size fields imply lifetime/bounds risks; security-critical flows (secure boot/auth/policy) are spread across modules and sensitive to ordering; migration compatibility depends on VMState stability.
- **Study notes:** Build a call graph starting at MMIO command handlers into `*_mm_*` protocol functions, then trace mutation points for `variables`, `var_policies`, and `used_storage`; audit where boot-phase flags gate write behavior and policy locking.

