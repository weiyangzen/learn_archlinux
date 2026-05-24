# Research: sources/base-system/efivar/src/include/efivar/efiboot-loadopt.h

Source group: `group-002005-ee11e71aebcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/efivar/src/include/efivar/efiboot-creator.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efiboot-creator.h)
- **Purpose:** Public `libefiboot` API for constructing EFI device-path blobs used in boot entries (file path and IPv4 boot path generation).
- **Important symbols/config:** `EFIBOOT_ABBREV_*` and `EFIBOOT_OPTIONS_*` flags control path abbreviation and error/signature behavior; key builders are `efi_generate_file_device_path*()` and `efi_generate_ipv4_device_path()`.
- **Dependencies:** Uses fixed-width types and `ssize_t`; semantically depends on EFI device-path types defined elsewhere (`efivar-dp` domain).
- **Integration role:** Low-level constructor layer that feeds boot option assembly (paired with load option APIs in `efiboot-loadopt.h`).
- **Risks:** Varargs-based option passing is flexible but weakly type-safe; caller must size buffers correctly and honor nonnull contracts.
- **Study notes:** Trace how `options`/varargs are consumed in implementation to map each flag to emitted nodes and error policy.

### [sources/base-system/efivar/src/include/efivar/efiboot-loadopt.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efiboot-loadopt.h)
- **Purpose:** API for creating, inspecting, validating, and argument-encoding EFI load options (`Boot####` payload format).
- **Important symbols/config:** Opaque `efi_load_option`; creation via `efi_loadopt_create()`, field accessors (`attrs`, `desc`, `path`, path length), optional-data extraction helpers, UTF-8/UCS-2 argument conversion helpers.
- **Dependencies:** Uses `efidp` type from device-path API; depends on EFI text encoding conventions (UCS-2 for firmware-facing strings).
- **Integration role:** Bridges generated device paths into full EFI load-option blobs that can be stored via `libefivar` variable APIs.
- **Risks:** Buffer-size and `limit` arguments are correctness-critical; malformed size usage can truncate/overrun parse operations.
- **Study notes:** Confirm exact load option binary layout assumptions in implementation and how `efi_loadopt_is_valid()` enforces them.

### [sources/base-system/efivar/src/include/efivar/efiboot.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efiboot.h)
- **Purpose:** Umbrella header for `libefiboot`.
- **Important symbols/config:** Exposes `efi_get_libefiboot_version()` and pulls in creator/loadopt APIs.
- **Dependencies:** Includes base `efivar.h` plus `efiboot-creator.h` and `efiboot-loadopt.h`.
- **Integration role:** Single include point for consumers manipulating EFI boot variables.
- **Risks:** Minimal in header itself; compatibility controlled through version query and included API stability.
- **Study notes:** Version function is the ABI handshake point for downstream tooling.

### [sources/base-system/efivar/src/include/efivar/efisec-secdb.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efisec-secdb.h)
- **Purpose:** API for parsing, modifying, serializing, and iterating EFI secure-boot signature databases (`PK`, `KEK`, `db`, `dbx`-style contents).
- **Important symbols/config:** Opaque `efi_secdb_t`; entry payload union `efi_secdb_data_t`; algorithm enum `efi_secdb_type_t`; behavior flags (`EFI_SECDB_SORT*`); visitor callback protocol.
- **Dependencies:** Relies on cryptographic payload types from `efisec-types.h` and GUID/time primitives from `efivar-types`.
- **Integration role:** Data-structure layer for secure-boot policy management before writing variables with `libefivar`.
- **Risks:** Correct algorithm/data-size pairing is caller responsibility; parse/edit/realize cycles need strict ownership and allocation handling.
- **Study notes:** Review how sort flags affect deterministic output ordering (important for reproducible secure-boot updates).

### [sources/base-system/efivar/src/include/efivar/efisec-types.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efisec-types.h)
- **Purpose:** Canonical type and constant definitions for EFI security databases, Authenticode certificates, and authenticated variable payloads.
- **Important symbols/config:** Hash/signature typedefs, secure variable names (`PK`, `KEK`, `db`, `dbx`, etc.), signature list/data structs, Windows certificate type constants, auth var structs including authentication v1/v2/v3 forms.
- **Dependencies:** Built on `efivar-types.h` (`efi_guid_t`, `efi_time_t`).
- **Integration role:** Shared schema contract used by `libefisec` parsing/building code and any caller constructing authenticated variable payloads.
- **Risks:** Many flexible-array and `aligned(1)` structures demand precise byte-level packing; comments note spec ambiguity for some v3 structs.
- **Study notes:** Map each struct to the UEFI spec section and verify alignment/packing assumptions against compiler behavior.

### [sources/base-system/efivar/src/include/efivar/efisec.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efisec.h)
- **Purpose:** Umbrella header for `libefisec`.
- **Important symbols/config:** Exposes `efi_get_libefisec_version()`; includes `efisec-types.h` and `efisec-secdb.h`.
- **Dependencies:** Depends on base `efivar.h` plus security-specific headers.
- **Integration role:** Single entry include for secure-boot DB manipulation APIs.
- **Risks:** Low in this header; primary concern is ABI/version compatibility.
- **Study notes:** Treat version function as capability/compatibility check for consumers.

### [sources/base-system/efivar/src/include/efivar/efivar-dp.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efivar-dp.h)
- **Purpose:** Core EFI device-path type system and helper API (`libefivar`) for building, parsing, formatting, validating, and combining path nodes.
- **Important symbols/config:**  
  - Extensive `EFIDP_*` type/subtype constants and packed structs for hardware/ACPI/message/media/BIOS nodes.  
  - Constructors (`efidp_make_*`), utility operations (`duplicate/append`), parser/formatter functions.  
  - Inline traversal/validation helpers (`efidp_next_node`, `efidp_size`, `efidp_is_valid`) and bitfield encode/decode macros.
- **Dependencies:** Uses `efi_guid_t`, `efi_ip_addr_t`, `errno`, and logging via `efi_error()` from `efivar.h`.
- **Integration role:** Foundational binary path representation used by boot-option creation (`libefiboot`) and EFI variable payload construction.
- **Risks:**  
  - Heavy pointer arithmetic and packed/flexible structures are error-prone for bounds/alignment.  
  - GCC statement-expression macros and compiler-specific attributes reduce portability.  
  - `efidp_is_valid()` logic appears fragile and merits close audit (loop/control-flow around end-node handling).
- **Study notes:** Prioritize tests/fuzzing around malformed nodes, multi-instance paths, and encode/decode macro edge cases.

### [sources/base-system/efivar/src/include/efivar/efivar-time.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efivar-time.h)
- **Purpose:** Conversion/utilities between standard C time APIs and EFI time representation.
- **Important symbols/config:** `tm_to_efi_time`, `efi_time_to_tm`, EFI equivalents of `asctime/gmtime/localtime/mktime/strptime/strftime`; conditional `EFIVAR_NO_EFI_TIME_T` guard behavior.
- **Dependencies:** Requires `efi_time_t` definition from `efivar-types.h` and standard `time`/`tm` concepts.
- **Integration role:** Supports authenticated-variable timestamps and human-readable tooling around EFI metadata.
- **Risks:** Timezone/daylight semantics and EFI-vs-UTC limitations can cause subtle correctness issues.
- **Study notes:** Verify caller expectations for timezone adjustment (`tzadj`) and round-trip fidelity across locale/timezone settings.

### [sources/base-system/efivar/src/include/efivar/efivar-types.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efivar-types.h)
- **Purpose:** Base EFI primitive types/constants shared across all libraries.
- **Important symbols/config:** `efi_guid_t`, endian-aware `EFI_GUID(...)` macro, IP/MAC structs, `efi_time_t` (with detailed UTC/leap-second caveat), EFI variable attribute bitmasks.
- **Dependencies:** `<stdint.h>` and host `BYTE_ORDER` macro.
- **Integration role:** ABI foundation for `libefivar`, `libefiboot`, and `libefisec`; nearly every public struct/function depends on these definitions.
- **Risks:** Cross-platform assumptions around `BYTE_ORDER` availability and exact-width/packing; documented leap-second mismatch means intentional temporal imprecision.
- **Study notes:** Confirm compile environment always provides endianness macros consistently with `efi_guid_t` serialization expectations.

### [sources/base-system/efivar/src/include/efivar/efivar.h](/home/sansha/Github/learn_archlinux/sources/base-system/efivar/src/include/efivar/efivar.h)
- **Purpose:** Main `libefivar` public API for EFI variable CRUD, enumeration, GUID conversion/mapping, import/export, and error/logging facilities.
- **Important symbols/config:**  
  - Variable ops: `efi_get_variable*`, `efi_set_variable`, `efi_append_variable`, `efi_del_variable`, iteration/chmod.  
  - GUID/name/symbol conversion family.  
  - Opaque `efi_variable_t` object model with set/get/realize and import/export helpers.  
  - Verbosity/error stack API and `EFIVAR_BUILD_ENVIRONMENT` stubs.
- **Dependencies:** Standard C/POSIX headers, `efivar-types.h`, optional `efivar-guids.h`, and includes `efivar-dp.h`/`efivar-time.h` at end.
- **Integration role:** Central orchestration layer: persistent variable I/O plus common services consumed by boot/security higher-level libraries.
- **Risks:**  
  - Caller-owned memory patterns across many APIs require disciplined lifecycle handling.  
  - Build-time conditional stubbing can hide runtime error reporting in some environments.  
  - Macro `efi_error_val` appears inconsistent (`msg` parameter but `fmt` used), worth verifying for correctness.
- **Study notes:** Document ownership contract per function and trace how error stack entries propagate through higher-level wrappers.

