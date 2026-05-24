# Research: sources/base-system/systemd/src/boot/generate-hwids-section.py

Source group: `group-008593-b0c3a7fa59be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/boot/devicetree.c`
- Purpose: Loads, validates, optionally fixups, installs, matches, and restores EFI DeviceTree blobs (DTB) for boot flow.
- Key symbols/config: `devicetree_state`, `FDT_V1_SIZE`, `devicetree_install*`, `devicetree_fixup()` using `EFI_DT_FIXUP_PROTOCOL` with `EFI_DT_APPLY_FIXUPS|EFI_DT_RESERVE_MEMORY`, `devicetree_match*_compatible`.
- Dependencies: EFI boot services (`AllocatePages`, `InstallConfigurationTable`, `LocateProtocol`), DT fixup protocol, helper macros (`ADD_SAFE`, `DIV_ROUND_UP`, endian helpers), configuration table lookup.
- Integration role: Used by stub/PE section selection paths to ensure DT compatibility and to publish UKI-provided DTB to firmware table.
- Risks: Parser is intentionally strict and returns unsupported/invalid quickly; DT struct walking only handles expected token flow and may reject unusual-but-valid trees; fixup reallocation path must preserve memory ownership sequencing.
- Study notes: Matching logic intentionally compares only first `"compatible"` string (device-model oriented), not full list.

## `sources/base-system/systemd/src/boot/devicetree.h`
- Purpose: Public interface/types for DTB handling in EFI boot code.
- Key symbols/config: `struct devicetree_state` (allocated addr/pages + original table), FDT token enums, `FdtHeader`, install/match/cleanup APIs.
- Dependencies: `efi.h` type system and EFI status model.
- Integration role: Contract consumed by PE loader logic and boot flow when selecting/installing DTs.
- Risks: Callers must maintain state lifecycle (`install`/`cleanup`) correctly to avoid leaked pages or stale table pointers.
- Study notes: Header encodes only minimal FDT constants required by local parser.

## `sources/base-system/systemd/src/boot/drivers.c`
- Purpose: Dynamically loads additional EFI drivers from `\EFI\systemd\drivers` and reconnects controllers so they bind.
- Key symbols/config: `load_one_driver()`, `load_drivers()`, `reconnect_all_drivers()`, filename filter by `EFI_MACHINE_TYPE_NAME ".efi"`.
- Dependencies: device-path utility, loaded-image protocol, EFI BS image load/start/connect APIs, logging.
- Integration role: Optional extensibility point for platform-specific drivers before continuing boot.
- Risks: Driver start may return `EFI_ABORTED` for “initializing driver” success semantics; reconnect loop ignores per-handle errors by design.
- Study notes: Directory scan excludes dotfiles/subdirs and performs best-effort loading.

## `sources/base-system/systemd/src/boot/drivers.h`
- Purpose: Public declarations for runtime driver loading/reconnect.
- Key symbols/config: `load_drivers()`, `reconnect_all_drivers()`.
- Dependencies: EFI and loaded-image protocol headers.
- Integration role: Called by higher-level boot path to activate sidecar drivers.
- Risks: None in header; behavior caveats are in implementation.
- Study notes: Narrow API surface.

## `sources/base-system/systemd/src/boot/edid.c`
- Purpose: Retrieves discovered display EDID and derives a panel ID string.
- Key symbols/config: `edid_get_discovered_panel_id()`, checks protocol presence and non-empty EDID, parses via `edid_parse_blob`, extracts via `edid_get_panel_id`.
- Dependencies: `EFI_EDID_DISCOVERED_PROTOCOL`, fundamental EDID parser.
- Integration role: Supplies display identity for boot UX or hardware-specific behavior.
- Risks: Returns `EFI_UNSUPPORTED` for many missing/empty cases; parsing failures map to compatibility/parameter errors.
- Study notes: Allocates fixed `char16_t[8]` output buffer for panel identifier.

## `sources/base-system/systemd/src/boot/edid.h`
- Purpose: Exposes EDID helper API and re-exports fundamental EDID definitions.
- Key symbols/config: `edid_get_discovered_panel_id()`.
- Dependencies: EFI types + `../fundamental/edid.h`.
- Integration role: Small shim layer between firmware protocol and shared EDID code.
- Risks: Caller owns returned buffer.
- Study notes: Minimal wrapper header.

## `sources/base-system/systemd/src/boot/efi-efivars.c`
- Purpose: Unified helpers for reading/writing EFI variables in typed forms.
- Key symbols/config: `efivar_set_raw/str16/uint*_le`, `efivar_get_*`, `efivar_unset`, `efivar_set_time_usec`, `get_os_indications_supported`.
- Dependencies: EFI runtime `GetVariable`/`SetVariable`, string/number utilities, time helper.
- Integration role: Core persistence/IPC layer across boot stages via EFI vars (loader metadata, measurements, flags).
- Risks: `efivar_get_boolean_u8()` does not validate size before dereference; type mismatch paths return `EFI_BUFFER_TOO_SMALL`/`EFI_INVALID_PARAMETER`.
- Study notes: Write helpers force BOOTSERVICE+RUNTIME access bits; unset path avoids unnecessary NVRAM writes.

## `sources/base-system/systemd/src/boot/efi-efivars.h`
- Purpose: Declarations for EFI variable helpers and shared loader vendor GUID.
- Key symbols/config: `LOADER_GUID`, set/get typed APIs, inline `efivar_get_raw()`.
- Dependencies: EFI base header + `efivars.h`.
- Integration role: Common include for all modules exporting/importing loader state vars.
- Risks: Misuse of flags/typed getters can cause interoperability issues.
- Study notes: Centralizes conversion conventions (LE integers, UTF-16 strings).

## `sources/base-system/systemd/src/boot/efi-firmware.c`
- Purpose: Validates custom `efifw` UKI blob header and compares embedded firmware ID.
- Key symbols/config: `efifw_validate_header()`, `efi_firmware_match_by_fwid()`.
- Dependencies: `EfiFwHeader` format, safe arithmetic helpers, string compare.
- Integration role: Enables selecting firmware payload sections by platform FWID.
- Risks: Strict NUL-termination requirement for `fwid`; malformed length fields are rejected early.
- Study notes: Supports extensible header (`header_len`) while requiring full blob bounds checks.

## `sources/base-system/systemd/src/boot/efi-firmware.h`
- Purpose: Defines custom efifw blob format and match API.
- Key symbols/config: `FWHEADERMAGIC`, `EfiFwHeader {magic,header_len,fwid_len,payload_len,payload[]}`.
- Dependencies: EFI types.
- Integration role: Consumed by PE section-selection logic.
- Risks: Caller must pass true blob length for safe validation.
- Study notes: Header explicitly allows future attribute growth via `header_len`.

## `sources/base-system/systemd/src/boot/efi-log.c`
- Purpose: Boot-time logging, log-level control, assertion/panic paths, stack protector fail hooks.
- Key symbols/config: `log_internal`, `log_wait`, `freeze`, `efi_assert`, `log_set_max_level*`, `__stack_chk_*`, optional RNG canary init.
- Dependencies: console text output protocol, SMBIOS OEM string parsing, RNG protocol, confidential-VM detection.
- Integration role: Diagnostic backbone across all boot modules.
- Risks: Panic/freeze are hard-stop loops; logging depends on firmware console behavior quirks.
- Study notes: SMBIOS-based log level is disabled in confidential VMs to avoid consuming SMBIOS there.

## `sources/base-system/systemd/src/boot/efi-log.h`
- Purpose: Logging API and macros with source location and EFI status integration.
- Key symbols/config: `LogLevel`, `log_*` macros, `log_full`, `STACK_PROTECTOR_RANDOM` gating of canary init symbol.
- Dependencies: EFI/string formatting headers.
- Integration role: Uniform logging call style across codebase.
- Risks: Format misuse still possible despite compiler attributes.
- Study notes: Includes `log_hexdump` debug helper macro.

## `sources/base-system/systemd/src/boot/efi-string-table.h`
- Purpose: Macro generators for enum/string lookup functions.
- Key symbols/config: `DEFINE_STRING_TABLE_LOOKUP*` macro family.
- Dependencies: `streq8`, `ELEMENTSOF`, assert/macro utilities.
- Integration role: Used for log level conversion and similar enum parsing.
- Risks: Requires backing `name##_table` correctness and contiguous enum indexing.
- Study notes: Provides public and static-scope variants.

## `sources/base-system/systemd/src/boot/efi-string.c`
- Purpose: Freestanding string/memory/printf utility implementation for EFI runtime and tests.
- Key symbols/config: dual 8/16-bit string ops, UTF-8→UCS-2 conversion, fnmatch, numeric parsing, line parser, status-aware `printf_internal`, custom `mem*`.
- Dependencies: boot/user-space split via `SD_BOOT`, allocation helpers, EFI console output, safe arithmetic macros.
- Integration role: Foundational utility layer used nearly everywhere in boot code.
- Risks: UTF conversion drops unsupported code points; custom printf intentionally partial; incorrect assumptions around format support can assert.
- Study notes: Newline normalization to `\r\n`; special `%m` maps EFI status names, not `errno`.

## `sources/base-system/systemd/src/boot/efi-string.h`
- Purpose: Declarations/inlines/macros for EFI string/memory/printf utility layer.
- Key symbols/config: `strlen8/16`, compare helpers, conversions, `efi_fnmatch`, parse helpers, `printf_status` APIs, freestanding `PRI*` macros under `SD_BOOT`.
- Dependencies: EFI base types and build mode (`SD_BOOT`).
- Integration role: Primary include for text/data formatting across boot modules.
- Risks: Behavior differs intentionally from libc in NULL handling.
- Study notes: Under `SD_BOOT`, standard `printf` macro redirects to EFI-aware formatter.

## `sources/base-system/systemd/src/boot/efi.h`
- Purpose: Core EFI abstraction/types/constants/protocol structs for freestanding boot code.
- Key symbols/config: EFI status codes/macros, memory types, protocol tables (`BS`, `RT`, `ST`), GUID helpers/constants, compile-time ABI sanity checks.
- Dependencies: fundamental EFI headers plus systemd utility headers.
- Integration role: Base contract for every EFI module.
- Risks: Any ABI mismatch is catastrophic; many codepaths rely on these exact packed layouts and calling conventions.
- Study notes: Defines `EFIAPI` as `ms_abi` on 64-bit x86; enforces little-endian hosted assumptions in `SD_BOOT`.

## `sources/base-system/systemd/src/boot/export-vars.c`
- Purpose: Populates common `Loader*` EFI variables if missing (device UUID/URL, image id, firmware info/type, PCR banks, keyboard layout).
- Key symbols/config: `export_common_variables()`.
- Dependencies: efivar helpers, partition/url discovery, HII query, TPM measurement helper for active PCR banks, device-path string conversion.
- Integration role: Bridges boot metadata to OS/user space via standard loader variables.
- Risks: Best-effort writes; missing `FilePath` or firmware protocol support leaves variables unset.
- Study notes: Avoids overwriting already-set variables to preserve upstream boot chain data.

## `sources/base-system/systemd/src/boot/export-vars.h`
- Purpose: API declaration for loader metadata export routine.
- Key symbols/config: `export_common_variables(EFI_LOADED_IMAGE_PROTOCOL*)`.
- Dependencies: loaded-image protocol types.
- Integration role: Called during boot initialization.
- Risks: None in header.
- Study notes: Single-function surface.

## `sources/base-system/systemd/src/boot/fuzz-bcd.c`
- Purpose: Fuzzer harness for BCD title extraction.
- Key symbols/config: `LLVMFuzzerTestOneInput`, size cap `100*1024`, `get_bcd_title`.
- Dependencies: fuzz infra, BCD parser, UTF-16 length helper.
- Integration role: Hardens parser against malformed boot config inputs.
- Risks: Limited semantic assertions (mainly termination/safety).
- Study notes: Mirrors boot.c input size constraint.

## `sources/base-system/systemd/src/boot/fuzz-efi-osrel.c`
- Purpose: Fuzzer harness for key/value line parser with attacker-controlled separators.
- Key symbols/config: `SEP_LEN=4`, separator must be NUL-terminated at `data[4]`, loops through `line_get_key_value`.
- Dependencies: `efi-string` parser, fuzz infra.
- Integration role: Stress-tests os-release style parsing.
- Risks: Harness filters input shape; may miss cases outside separator model.
- Study notes: Uses `memdup_suffix0` to ensure mutable NUL-terminated buffer.

## `sources/base-system/systemd/src/boot/fuzz-efi-printf.c`
- Purpose: Fuzzer harness for EFI printf formatter across many specifier/flag combinations.
- Key symbols/config: packed `Input` struct, repeated `xasprintf_status` invocations through `PRINTF_ONE`.
- Dependencies: EFI string formatter, fuzz infra.
- Integration role: Protects custom `printf_internal` from crashes/overflows/assert edge cases.
- Risks: Struct-cast input model can under-exercise arbitrary format-string grammar mutations.
- Study notes: Explicitly stresses width/precision/sign/length variants.

## `sources/base-system/systemd/src/boot/fuzz-efi-string.c`
- Purpose: Fuzzer harness for numeric parsers and `efi_fnmatch`.
- Key symbols/config: splits input into pattern/haystack using first `size_t`, tests `parse_number8/16` tail behavior.
- Dependencies: `efi-string` APIs, fuzz infra.
- Integration role: Validates parser robustness under malformed UTF-16/byte inputs.
- Risks: Requires minimum UTF-16 element counts; some malformed ranges pruned early.
- Study notes: Helper enforces terminating NUL in cloned UTF-16 buffers.

## `sources/base-system/systemd/src/boot/generate-hwids-section.py`
- Purpose: Build helper that converts HWID directory data into a C byte-array source file.
- Key symbols/config: imports `ukify.parse_hwid_dir`, emits `hwids_section_data[]` and `hwids_section_len`.
- Dependencies: local `../ukify/ukify` template module, Python runtime.
- Integration role: Produces generated source used in tests and/or HWID matching paths.
- Risks: Runtime import path coupling to source tree layout.
- Study notes: Fixed `BYTES_PER_LINE=16` for generated formatting.

## `sources/base-system/systemd/src/boot/graphics.c`
- Purpose: Switches firmware console between text and graphics modes.
- Key symbols/config: `graphics_mode(bool on)`, `EFI_CONSOLE_CONTROL_PROTOCOL`.
- Dependencies: console-control protocol, text output, logging wait.
- Integration role: Prepares display mode for boot UI transitions.
- Risks: Protocol is nonstandard and may be absent; firmware may toggle cursor unexpectedly.
- Study notes: Treats missing protocol as non-fatal success.

## `sources/base-system/systemd/src/boot/graphics.h`
- Purpose: API declaration for console mode switching.
- Key symbols/config: `graphics_mode(bool on)`.
- Dependencies: EFI types.
- Integration role: Called by UI/boot rendering components.
- Risks: Caller should tolerate `EFI_SUCCESS` no-op semantics on unsupported firmware.
- Study notes: Tiny interface.

## `sources/base-system/systemd/src/boot/hii.c`
- Purpose: Queries HII keyboard layout and extracts RFC 4646 language tag from descriptor bundle.
- Key symbols/config: `hii_query_keyboard_layout_language()`, two-call size/query pattern for `GetKeyboardLayout`.
- Dependencies: HII database protocol, logging, memory utilities.
- Integration role: Feeds `LoaderKeyboardLayout` export for OS keymap selection.
- Risks: Many strict bounds/consistency checks can drop malformed-but-present firmware data.
- Study notes: Language tag parsing expects first descriptor token terminated by space.

## `sources/base-system/systemd/src/boot/hii.h`
- Purpose: Public declaration and behavior contract for HII keyboard-layout language query.
- Key symbols/config: `hii_query_keyboard_layout_language()`.
- Dependencies: EFI base types.
- Integration role: Used by `export-vars.c`.
- Risks: Returns `NULL` on all malformed/unavailable cases; caller must treat as best-effort.
- Study notes: Docstring clearly states failure semantics.

## `sources/base-system/systemd/src/boot/initrd.c`
- Purpose: Implements Linux initrd delivery via `LINUX_INITRD_MEDIA_GUID` `LoadFile2` protocol; supports register/unregister/read/combine.
- Key symbols/config: `initrd_loader`, static vendor device path, `initrd_load_file`, `initrd_register/unregister/read_previous`, `combine_initrds`.
- Dependencies: EFI device-path and load-file protocols, iovec/page alloc helpers, logging.
- Integration role: Core mechanism for passing initrds to EFI-stub kernels (and preserving prior registered initrd).
- Risks: Protocol ownership interplay is subtle (intentionally leaves foreign handle alive when stripping device path); repeated unregister loop capped at 16 attempts.
- Study notes: `combine_initrds` 4-byte aligns each component and zero-pads for safety.

## `sources/base-system/systemd/src/boot/initrd.h`
- Purpose: Public interface for initrd protocol registration and memory combination utilities.
- Key symbols/config: `initrd_register`, `initrd_unregister`, `cleanup_initrd`, `initrd_read_previous`, `combine_initrds`.
- Dependencies: EFI, iovec, page helpers.
- Integration role: Used by Linux execution paths.
- Risks: Caller must honor cleanup semantics for handle lifetime.
- Study notes: Cleanup helper resets handle to `NULL`.

## `sources/base-system/systemd/src/boot/line-edit.c`
- Purpose: Interactive command-line editor for boot menu entry editing.
- Key symbols/config: `line_edit()`, cursor/window tracking (`first`, `cursor`), keymap handling (Emacs-like controls, word kill/move).
- Dependencies: console key read/print APIs, string utilities.
- Integration role: User interaction layer for editable boot options.
- Risks: Fixed buffer growth policy (`len+1024`) and printable range assumptions; relies on firmware key event consistency with many compatibility workarounds.
- Study notes: Implements blinking cursor via timed repaint loop and key-read timeout polling.

## `sources/base-system/systemd/src/boot/line-edit.h`
- Purpose: API declaration for boot line editor.
- Key symbols/config: `line_edit(char16_t **line_in, size_t x_max, size_t y_pos)`.
- Dependencies: EFI base types.
- Integration role: Consumed by boot UI/menu module.
- Risks: Caller passes mutable/owned line pointer.
- Study notes: Return value indicates execute/cancel decision.

## `sources/base-system/systemd/src/boot/linux.c`
- Purpose: Main Linux EFI-stub execution path (modern protocol), including shim-aware loading, NX/W^X handling, manual PE section load fallback.
- Key symbols/config: `linux_exec()`, `load_via_boot_services()`, `validate_payload()`, `memory_mark_ro_x()/memory_mark_rw_nx()`.
- Dependencies: PE parsing, initrd registration, secure-boot/shim/security-override helpers, memory attribute protocol.
- Integration role: Central kernel handoff implementation for non-legacy kernels.
- Risks: Multiple security-sensitive branches (shim behavior, security override, reloc/no-reloc assumptions); memory attribute restore on failure is essential to avoid `FreePages` crashes.
- Study notes: Falls back to x86 handover path when `pe_kernel_info()` returns `EFI_UNSUPPORTED`.

## `sources/base-system/systemd/src/boot/linux.h`
- Purpose: Declares Linux execution APIs for modern and legacy handover paths.
- Key symbols/config: `linux_exec()`, `linux_exec_efi_handover()`.
- Dependencies: EFI and iovec types.
- Integration role: Interface shared between generic and x86-specific implementations.
- Risks: Callers must provide valid kernel/initrd iovecs.
- Study notes: Explicitly exposes legacy x86 helper for conditional use.

## `sources/base-system/systemd/src/boot/linux_x86.c`
- Purpose: Legacy x86 EFI handover boot protocol support for pre-5.8 kernels (or kernels lacking modern initrd media support).
- Key symbols/config: `SetupHeader`, `BootParams`, `linux_efi_handover()`, `linux_exec_efi_handover()`, constants for protocol versions/flags.
- Dependencies: EFI logging/util memory/page alloc helpers.
- Integration role: Compatibility fallback path from `linux.c` on x86/x86_64.
- Risks: Complex address constraints (<4G paths), manual relocation/copy logic, cmdline ASCII coercion, protocol-version-dependent behavior.
- Study notes: Handles mixed-mode case and high-bit cmdline/initrd pointers via extended fields where available.

## `sources/base-system/systemd/src/boot/measure-smbios.c`
- Purpose: Measures selected SMBIOS structures into TPM PCR and records completion marker variable.
- Key symbols/config: `measure_smbios()`, per-type handlers (type 1/2/11), event tags like `SMBIOS_TYPE1_EVENT_TAG_ID`.
- Dependencies: TPM measurement APIs, SMBIOS iterator, efivar helpers.
- Integration role: Boot integrity measurement chain; avoids duplicate extension when both sd-boot and sd-stub run.
- Risks: Incorrect repeat measurement would alter PCR state; code mitigates via `LoaderPcrSMBIOS` guard.
- Study notes: Type 1 `wake_up_type` is zeroed before hashing to remove non-deterministic field.

## `sources/base-system/systemd/src/boot/measure-smbios.h`
- Purpose: Declares SMBIOS measurement routine and documents deduplication semantics.
- Key symbols/config: `measure_smbios()`.
- Dependencies: none beyond include guards.
- Integration role: Shared callpoint in boot components.
- Risks: Contract depends on shared variable naming consistency.
- Study notes: Header comment describes rationale and PCR index usage.

## `sources/base-system/systemd/src/boot/measure.c`
- Purpose: TPM2/CC measurement and event-log abstraction (EV_IPL and tagged events), capability probing, utility wrappers.
- Key symbols/config: `tpm_present`, `tpm_get_active_pcr_banks`, `tpm_log_ipl_event*`, `tpm_log_tagged_event`, `tpm_log_load_options`.
- Dependencies: `EFI_TCG2_PROTOCOL`, `EFI_CC_MEASUREMENT_PROTOCOL`, logging, string conversion.
- Integration role: Security measurement backend used by loader/stub features.
- Risks: Must keep dual-measure behavior (TPM + CC) consistent; protocol capability/version checks gate feature availability.
- Study notes: Tagged events are TPM-only; CC falls back to IPL-style log entry.

## `sources/base-system/systemd/src/boot/measure.h`
- Purpose: Public TPM measurement API with compile-time stubs when `ENABLE_TPM` is off.
- Key symbols/config: API declarations + no-op inline implementations under `#else`.
- Dependencies: EFI types and `ENABLE_TPM` config.
- Integration role: Keeps call sites simple regardless of TPM build option.
- Risks: In no-TPM builds, callers may silently lose measurement unless they inspect `ret_measured`.
- Study notes: API consistently reports success while indicating measured/not-measured via out param.

## `sources/base-system/systemd/src/boot/meson.build`
- Purpose: Full build orchestration for EFI boot components, tests/fuzzers, generated sources, per-arch flags, linking, and elf→efi conversion.
- Key symbols/config: `efi_conf` generation, `ENABLE_TPM`, SBAT options, `efi_c_args`/`efi_c_ld_args`, `libefi_sources`, `systemd_boot_sources`, `stub_sources`, fuzz/test targets.
- Dependencies: Meson options/toolchain capabilities, `elf2efi.py`, optional `ukify`/hwids generation.
- Integration role: Defines what gets compiled into `systemd-boot*.efi`, `linux*.efi.stub`, addon stubs, and QA targets.
- Risks: Toolchain/arch conditional complexity (LTO, static-pie, ABI flags) can create subtle build portability failures.
- Study notes: Uses aggressive freestanding/linker hardening flags and architecture-specific overrides.

## `sources/base-system/systemd/src/boot/part-discovery.c`
- Purpose: GPT-based partition discovery/opening, including El Torito fallback for partition UUID extraction.
- Key symbols/config: GPT structs (`GptHeader`, `EFI_PARTITION_ENTRY`), `verify_gpt`, `read_gpt_entries`, `partition_open`, `disk_get_part_uuid` + `_eltorito` fallback.
- Dependencies: block/disk IO protocols, device-path utilities, CRC32 via boot services, logging.
- Integration role: Finds XBOOTLDR/ESP and exports loader partition identity.
- Risks: Firmware media/path inconsistencies; sector-size probing on El Torito is heuristic; strict GPT checks may skip partially damaged tables.
- Study notes: Primary + backup GPT probing strategy, plus extra last-LBA fallback.

## `sources/base-system/systemd/src/boot/part-discovery.h`
- Purpose: Partition discovery API and GUID constants for XBOOTLDR/ESP.
- Key symbols/config: `XBOOTLDR_GUID`, `ESP_GUID`, `partition_open`, `disk_get_part_uuid`.
- Dependencies: EFI types.
- Integration role: Used by var export and filesystem selection logic.
- Risks: GUID constants must remain exact to discover correct partitions.
- Study notes: Minimal public contract.

## `sources/base-system/systemd/src/boot/pe.c`
- Purpose: PE parsing/validation and section-location engine for kernel/stub artifacts, including DTB/HWID/efifw selection logic and profile section slicing.
- Key symbols/config: DOS/PE header structs, `pe_kernel_info`, `pe_kernel_check_no_relocation`, `pe_kernel_check_nx_compat`, `pe_section_table_from_*`, `pe_memory_locate_sections`, `pe_locate_profile_sections`.
- Dependencies: CHID/HWID matching, devicetree and efifw matching, logging, safe arithmetic helpers.
- Integration role: Critical parser used by Linux execution path and section-based payload extraction.
- Risks: Security-sensitive parser surface; compatibility path (machine mismatch + `.compat`) and section bounds checks must remain strict.
- Study notes: `.dtbauto`/`.efifw` selection can depend on firmware DT presence and `.hwids` device matching; first matching section wins.

