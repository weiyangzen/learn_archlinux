# Research: sources/base-system/systemd/src/boot/proto/shell-parameters.h

Source group: `group-008597-2ce4dd8b3fcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/boot/proto/block-io.h`
- Purpose: UEFI Block I/O protocol surface for sector-based media access/reset/flush.
- Important symbols/configuration: `EFI_BLOCK_IO_PROTOCOL_GUID`; `Media` descriptor (`MediaId`, `BlockSize`, `LastBlock`, alignment/granularity fields); ops `Reset`, `ReadBlocks`, `WriteBlocks`, `FlushBlocks`.
- Dependencies: `efi.h` types (`EFI_STATUS`, `EFI_LBA`, `EFIAPI`, `bool`, `size_t`).
- Integration role: Low-level boot-time disk access, often paired with higher-level filesystem/path logic.
- Risks: Must honor `MediaId` freshness and `BlockSize` multiples; wrong buffer alignment/size can fail on strict firmware.
- Study notes: Compare with `disk-io.h` (byte-offset API) to understand when callers choose block vs byte semantics.

## `sources/base-system/systemd/src/boot/proto/cc-measurement.h`
- Purpose: Confidential-computing measurement protocol definitions for measured boot in CVMs.
- Important symbols/configuration: `EFI_CC_MEASUREMENT_PROTOCOL_GUID`; `EFI_CC_BOOT_SERVICE_CAPABILITY`; packed `EFI_CC_EVENT_HEADER`/`EFI_CC_EVENT`; `MapPcrToMrIndex` and `HashLogExtendEvent`.
- Dependencies: `efi.h`; packed layout assumptions (`_packed_`), physical-address hashing inputs.
- Integration role: CC equivalent to TPM TCG2 flows, with event log interoperability via TCG2 format constants.
- Risks: Event struct packing/version mismatches can corrupt logs; PCR→MR mapping is vendor/platform-specific.
- Study notes: Read alongside `tcg.h` to map common patterns and differences (`PCRIndex` vs `MrIndex`).

## `sources/base-system/systemd/src/boot/proto/console-control.h`
- Purpose: Firmware console mode control (text vs graphics) and optional stdin lock.
- Important symbols/configuration: `EFI_CONSOLE_CONTROL_PROTOCOL_GUID`; `EFI_CONSOLE_CONTROL_SCREEN_MODE`; ops `GetMode`, `SetMode`, `LockStdIn`.
- Dependencies: `efi.h` basic protocol/function-pointer types.
- Integration role: Boot UI handoff control before/after graphics initialization.
- Risks: `LockStdIn` behavior is firmware-dependent; switching modes can disrupt expected output device state.
- Study notes: Cross-check with `simple-text-io.h` and `graphics-output.h` for complete console pipeline behavior.

## `sources/base-system/systemd/src/boot/proto/device-path.h`
- Purpose: Core UEFI device-path node/type definitions plus text conversion protocols.
- Important symbols/configuration: three GUIDs (path protocol, to-text, from-text), type/subtype enums, path structs (`ACPI_HID_DEVICE_PATH`, `HARDDRIVE_DEVICE_PATH`, `FILEPATH_DEVICE_PATH`, `URI_DEVICE_PATH`), `EISA_PNP_ID`.
- Dependencies: `efi.h`; strict binary layout via `_packed_`; compile-time size assertion on `CDROM_DEVICE_PATH`.
- Integration role: Canonical addressing of boot devices/files/network targets and conversion to/from human-readable form.
- Risks: Parsing depends on exact `Length`, type/subtype, and packing; typoed function names (`ConvertTextToDevicNode/Path`) must match declaration usage.
- Study notes: Essential for boot-entry resolution and security checks that consume `EFI_DEVICE_PATH`.

## `sources/base-system/systemd/src/boot/proto/disk-io.h`
- Purpose: Byte-offset disk read/write protocol abstraction.
- Important symbols/configuration: `EFI_DISK_IO_PROTOCOL_GUID`; `Revision`; `ReadDisk`/`WriteDisk` with `Offset` in bytes.
- Dependencies: `efi.h`, especially `EFI_STATUS`, `size_t`.
- Integration role: Convenient unaligned/byte-granular IO above block protocol.
- Risks: Firmware may internally require block alignment despite byte API; stale `MediaId` handling still applies.
- Study notes: Contrast call sites with `block-io.h` to detect assumptions about sector alignment.

## `sources/base-system/systemd/src/boot/proto/dt-fixup.h`
- Purpose: Device Tree fixup protocol and DTB table GUID for firmware-side FDT mutation.
- Important symbols/configuration: `EFI_DTB_TABLE_GUID`, `EFI_DT_FIXUP_PROTOCOL_GUID`, revision constant, flags `EFI_DT_APPLY_FIXUPS` and `EFI_DT_RESERVE_MEMORY`, `Fixup()` signature.
- Dependencies: `efi.h`; caller supplies mutable FDT buffer and size pointer.
- Integration role: ARM/DT-based boot environments where firmware adjusts DT before kernel handoff.
- Risks: Buffer sizing and in-place mutation errors; wrong flags can miss reserved memory or required nodes.
- Study notes: Verify whether caller retries on `BufferSize` growth patterns.

## `sources/base-system/systemd/src/boot/proto/edid-discovered.h`
- Purpose: EDID discovery protocol payload for display capability data.
- Important symbols/configuration: `EFI_EDID_DISCOVERED_PROTOCOL_GUID`; struct fields `SizeOfEdid`, `Edid`.
- Dependencies: `efi.h` scalar types.
- Integration role: Early graphics mode selection based on monitor-reported capabilities.
- Risks: Pointer lifetime/ownership is firmware-defined; missing/invalid EDID must be handled gracefully.
- Study notes: Useful with GOP mode probing in `graphics-output.h`.

## `sources/base-system/systemd/src/boot/proto/file-io.h`
- Purpose: UEFI filesystem and file-handle protocol declarations.
- Important symbols/configuration: `EFI_SIMPLE_FILE_SYSTEM_PROTOCOL_GUID`, `EFI_FILE_INFO_ID`; file mode/attribute flags; `EFI_FILE_INFO` flexible filename; `EFI_FILE_INFO_MIN_SIZE` workaround for broken firmware; `EFI_FILE_PROTOCOL` operation table.
- Dependencies: `efi.h` (`EFI_TIME`, `EFI_GUID`, etc.), `offsetof`.
- Integration role: Loader config/kernel/initrd discovery and reads from EFI-accessible volumes.
- Risks: Firmware bug note on directory iteration is critical; buffer-size negotiation on `GetInfo`/`Read` often error-prone.
- Study notes: Treat `OpenEx/ReadEx/...` placeholders as unsupported unless explicitly wired elsewhere.

## `sources/base-system/systemd/src/boot/proto/graphics-output.h`
- Purpose: GOP protocol definitions for graphics mode query/set and blit operations.
- Important symbols/configuration: `EFI_GRAPHICS_OUTPUT_PROTOCOL_GUID`; pixel-format enums; `EFI_GRAPHICS_OUTPUT_MODE_INFORMATION`; `Blt` ops; `Mode` state (`FrameBufferBase`, `FrameBufferSize`).
- Dependencies: `efi.h` for addresses/status/types.
- Integration role: Graphical boot rendering and framebuffer handoff metadata.
- Risks: Pixel format/scanline assumptions can break rendering; framebuffer writes require strict bounds.
- Study notes: Pair with console control to understand text/graphics transitions.

## `sources/base-system/systemd/src/boot/proto/hii-database.h`
- Purpose: HII database protocol and keyboard layout package structures.
- Important symbols/configuration: `EFI_HII_DATABASE_PROTOCOL_GUID`; package list/header structs; notify callback typedef; keyboard layout structs marked packed; detailed description-string bundle format note.
- Dependencies: `efi.h`; packing-sensitive binary parsing.
- Integration role: Firmware UI/resource packages and keyboard layout enumeration/selection.
- Risks: High alignment/offset sensitivity (`LayoutDescriptorStringOffset` at non-natural alignment); malformed package parsing risk.
- Study notes: Comments capture spec-vs-practice behavior (UTF-16 language tags), valuable for robust parser implementation.

## `sources/base-system/systemd/src/boot/proto/load-file.h`
- Purpose: LoadFile/LoadFile2 protocol for retrieving boot artifacts via device path.
- Important symbols/configuration: `EFI_LOAD_FILE_PROTOCOL_GUID`, `EFI_LOAD_FILE2_PROTOCOL_GUID`; shared struct alias; `LoadFile()` with `BootPolicy` and buffer-size negotiation.
- Dependencies: `efi.h`, `EFI_DEVICE_PATH`.
- Integration role: Network/firmware-specific loaders where file semantics are abstracted behind device-path transport.
- Risks: Two-call size discovery patterns required; `BootPolicy` can alter firmware behavior materially.
- Study notes: Distinct from filesystem `Open/Read`; transport may be non-disk.

## `sources/base-system/systemd/src/boot/proto/loaded-image.h`
- Purpose: Metadata contract for the currently loaded EFI image.
- Important symbols/configuration: `EFI_LOADED_IMAGE_PROTOCOL_GUID`, `EFI_LOADED_IMAGE_DEVICE_PATH_PROTOCOL_GUID`; entry-point typedef; fields for parent/device/file path, load options, image base/size, memory types, unload callback.
- Dependencies: `efi.h` core handle/system-table/device-path/memory-type definitions.
- Integration role: Primary context object for boot manager/loader logic.
- Risks: `LoadOptions` parsing depends on caller conventions and encoding; unload behavior may be firmware-specific.
- Study notes: Central for retrieving invocation context and locating sibling resources.

## `sources/base-system/systemd/src/boot/proto/memory-attribute.h`
- Purpose: API for querying/setting page-level memory protection attributes.
- Important symbols/configuration: `EFI_MEMORY_ATTRIBUTE_PROTOCOL_GUID`; flags `EFI_MEMORY_RP`, `EFI_MEMORY_XP`, `EFI_MEMORY_RO`; methods `Get/Set/ClearMemoryAttributes`.
- Dependencies: `efi.h` physical address and status types.
- Integration role: Boot-time hardening (read-only/non-exec/protected ranges).
- Risks: Incorrect range/attribute operations can break runtime services or image execution.
- Study notes: Confirm firmware support before relying on protections; partial implementations are common.

## `sources/base-system/systemd/src/boot/proto/pci-io.h`
- Purpose: Minimal PCI I/O protocol shape, mainly to access PCI config-space reads.
- Important symbols/configuration: `EFI_PCI_IO_PROTOCOL_GUID`; width enum; config read/write callback type; truncated struct with ordering constraints; virtio console vendor/device IDs.
- Dependencies: `efi.h`; ABI depends on exact function-pointer slot layout before `Pci`.
- Integration role: Hardware detection (notably virtio console) during EFI stage.
- Risks: “Minimal definition” is fragile if firmware ABI assumptions differ; wrong struct layout causes invalid calls.
- Study notes: Validate against upstream UEFI/EDK2 struct if extending beyond `Pci.Read`.

## `sources/base-system/systemd/src/boot/proto/rng.h`
- Purpose: UEFI RNG protocol declarations for entropy retrieval.
- Important symbols/configuration: `EFI_RNG_PROTOCOL_GUID`; `GetInfo` for algorithm GUIDs; `GetRNG` for bytes with optional algorithm selection.
- Dependencies: `efi.h`.
- Integration role: Early random seeding in bootloader context.
- Risks: Algorithm availability varies; failure handling is critical to avoid weak entropy assumptions.
- Study notes: Callers should handle `RNGAlgorithm == NULL` semantics per UEFI behavior.

## `sources/base-system/systemd/src/boot/proto/security-arch.h`
- Purpose: Security Architecture protocols for image/file authentication policy checks.
- Important symbols/configuration: `EFI_SECURITY_ARCH_PROTOCOL_GUID`, `EFI_SECURITY2_ARCH_PROTOCOL_GUID`; callback typedefs `FileAuthenticationState` and `FileAuthentication`; one-function structs.
- Dependencies: `efi.h`, `EFI_DEVICE_PATH`.
- Integration role: Secure boot decision hooks during load/execute flow.
- Risks: API version split (`Security` vs `Security2`) and differing parameter sets can cause incorrect hook usage.
- Study notes: Understand interaction with `LoadImage`/`StartImage` path in surrounding boot code.

## `sources/base-system/systemd/src/boot/proto/shell-parameters.h`
- Purpose: EFI shell invocation arguments/stdio protocol payload.
- Important symbols/configuration: `EFI_SHELL_PARAMETERS_PROTOCOL_GUID`; `Argv`, `Argc`, and stdio handle pointers.
- Dependencies: `efi.h`.
- Integration role: Command-style EFI app argument ingestion.
- Risks: Availability only in shell-launched contexts; stdio pointers are opaque and protocol-specific.
- Study notes: Useful fallback when loaded-image options are absent or differently encoded.

## `sources/base-system/systemd/src/boot/proto/simple-text-io.h`
- Purpose: Text input/output protocols, key state/scancode constants, and text attribute macros.
- Important symbols/configuration: input/output protocol GUIDs; modifier/toggle bitmasks; color constants and `EFI_TEXT_ATTR`; scan-code table; structs `EFI_INPUT_KEY`, `EFI_KEY_STATE`, `EFI_KEY_DATA`; protocol method tables and mode struct.
- Dependencies: `efi.h`; event-driven input (`EFI_EVENT`).
- Integration role: Interactive boot UI, keyboard handling, and console text rendering.
- Risks: Unicode vs scan-code handling edge cases; firmware variance in `SimpleTextInputEx` support and key state reporting.
- Study notes: Mode struct uses signed `int32_t`; ensure caller type compatibility when mixing with `size_t` APIs.

## `sources/base-system/systemd/src/boot/proto/tcg.h`
- Purpose: TCG2 TPM measured-boot protocol declarations.
- Important symbols/configuration: `EFI_TCG2_PROTOCOL_GUID`; capability/version structs; packed event headers/events/tagged events; constants `EV_IPL`, `EV_EVENT_TAG`; methods `GetCapability`, `HashLogExtendEvent`, `GetActivePcrBanks`.
- Dependencies: `efi.h`; packed binary event format.
- Integration role: Standard TPM PCR measurement/event-log extension at EFI stage.
- Risks: Event header version/size mistakes break attestation logs; unsupported/disabled TPM banks require graceful fallback.
- Study notes: Structurally parallels `cc-measurement.h`; useful for unified measurement abstraction design.

