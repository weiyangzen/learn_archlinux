# Research: sources/base-system/efivar/src/efivar_endian.h

Source group: `group-002000-529efa2348cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/efivar/src/.gitignore`
- **Purpose:** Keeps build outputs and generated sources out of VCS.
- **Key config:** Ignores binaries (`efivar`, `efisecdb`, `sbchooser`, tests), generated C/headers (`guid-symbols.c`, `efivar-guids.h`), and helper artifacts; explicitly **unignores** `guids.S`.
- **Integration role:** Matches generator flow (`makeguids`) used by Make/Android builds.
- **Risks / study notes:** If generator outputs are renamed, ignore rules can drift and pollute commits.

## `sources/base-system/efivar/src/Android.mk`
- **Purpose:** Android build recipe for host tool `makeguids` and static `libefivar`.
- **Key symbols/config:** `LOCAL_MODULE`, `LIBEFIBOOT_SOURCES`, `LIBEFIVAR_SOURCES`, `LOCAL_GENERATED_SOURCES`; generates `efivar-guids.h` + `guid-symbols.c` from `guids.txt`.
- **Dependencies:** Android build macros, host `-ldl`, `include/version.mk`.
- **Integration role:** Android-specific parallel of upstream Makefile pipeline.
- **Risks / study notes:** Source lists differ from GNU Makefile (possible feature skew across platforms).

## `sources/base-system/efivar/src/Makefile`
- **Purpose:** Primary build orchestration for libs, CLIs, generated GUID code, install/test/ABI checks.
- **Key symbols/config:** `LIBTARGETS`, `BINTARGETS`, `GENERATED_SOURCES`, `makeguids` rule, `abicheck/abixml`, static/shared variants.
- **Dependencies:** Top-level include rules (`deprecated.mk`, `version.mk`, `rules.mk`, `defaults.mk`), host toolchain, OpenSSL `crypto`, `dl`, `pthread`.
- **Integration role:** Central integration point for `libefivar`, `libefiboot`, `libefisec`, and tools (`efivar`, `efisecdb`, `sbchooser`).
- **Risks / study notes:** Complex conditional/dependency graph; ABI suppression and generated-source ordering are critical to reproducible builds.

## `sources/base-system/efivar/src/abignore`
- **Purpose:** ABI-compliance suppression rules for expected/acceptable API/ABI differences.
- **Key symbols/config:** `[suppress_type]`, `[suppress_function]`, `[suppress_variable]` patterns for `libefivar|libefiboot|libefisec`.
- **Dependencies:** Consumed by ABI tooling (abigail flow in Makefile targets).
- **Integration role:** Prevents CI/release noise from known harmless ABI churn (e.g., glibc `FILE` internals, added GUID variables).
- **Risks / study notes:** Over-broad regex suppressions can hide real regressions.

## `sources/base-system/efivar/src/authenticode.c`
- **Purpose:** Computes Authenticode digests over PE images (SHA256/SHA384/SHA512).
- **Key symbols/config:** `digest_buffer_t`, `generate_authenticode_begin/digest/final`, `update_all_hashes`, `fmt_digest`, `ALIGNMENT_PADDING`.
- **Dependencies:** OpenSSL EVP/OBJ APIs, PE parsing types/functions from `sbchooser` context (`pe_file_t`, sections, `get_section_vma`).
- **Integration role:** Security path for `sbchooser` verification/signature workflows.
- **Risks / study notes:** Manual PE-range math and section sorting are error-prone; any bounds bug can produce wrong hashes or memory faults.

## `sources/base-system/efivar/src/compiler.h`
- **Purpose:** Compiler/attribute/overflow helper macro layer.
- **Key symbols/config:** `GNUC_PREREQ`, `CLANG_PREREQ`, visibility/format attributes, `VERSION(sym,ver)`, alignment and checked arithmetic macros.
- **Dependencies:** GCC/Clang extensions and inline asm/symver behavior.
- **Integration role:** Shared portability/annotation substrate across the codebase.
- **Risks / study notes:** `checked_div` uses `True/False` identifiers (non-standard in C); likely portability/compile risk unless defined elsewhere.

## `sources/base-system/efivar/src/crc32.c`
- **Purpose:** Table-driven CRC32 implementation.
- **Key symbols/config:** Static `crc32_tab[256]`, `crc32(buf,len,seed)`.
- **Dependencies:** `<stdint.h>` only.
- **Integration role:** Used by variable import/export integrity checks and GPT-related checksums.
- **Risks / study notes:** No hardware acceleration path; correctness depends on callers choosing proper seed/xor convention.

## `sources/base-system/efivar/src/crc32.h`
- **Purpose:** Public CRC32 declarations and EFI-specific wrapper.
- **Key symbols/config:** `crc32()`, inline `efi_crc32()` with `~0` seed/final xor.
- **Dependencies:** `crc32.c`.
- **Integration role:** Normalizes EFI CRC behavior across modules.
- **Risks / study notes:** Misusing `crc32()` vs `efi_crc32()` can silently break on-disk/on-wire compatibility.

## `sources/base-system/efivar/src/creator.c`
- **Purpose:** Builds EFI file/network device paths from filesystem paths/devices.
- **Key symbols/config:** `efi_generate_file_device_path*`, `efi_va_generate_file_device_path_from_esp`, `find_file`, `make_ipv4_path`, `tilt_slashes`.
- **Dependencies:** `device_get`, partition helpers, DP constructors (`efidp_make_*`), Linux mount/proc data.
- **Integration role:** `libefiboot` path-construction engine for boot entries.
- **Risks / study notes:** Path/device inference is Linux-centric; symlink handling in `find_file()` uses `stat`-based flow and is fragile.

## `sources/base-system/efivar/src/diag.h`
- **Purpose:** Compiler diagnostic policy wrapper.
- **Key symbols/config:** Warning suppressions/escalations for GCC/Clang; toggles by `EFIVAR_SYNTAX_CHECKING`.
- **Dependencies:** Compiler pragma support.
- **Integration role:** Enforces stricter unused-* errors in normal builds while relaxing syntax-check mode.
- **Risks / study notes:** Aggressive warning-to-error settings can break with new compiler versions.

## `sources/base-system/efivar/src/disk.c`
- **Purpose:** Partition metadata extraction and HD() device-node creation for MBR/GPT disks.
- **Key symbols/config:** `is_partitioned`, `make_hd_dn`, `get_partition_info`, MBR signature creation, GPT fallback.
- **Dependencies:** `gpt_disk_get_partition_info`, ioctls (`BLKGETSIZE`, FreeBSD disk ioctls), `efidp_make_hd`.
- **Integration role:** Backend for path creation and boot option generation.
- **Risks / study notes:** Extended MBR partitions intentionally unsupported; ioctl/platform branching can fail on uncommon device types.

## `sources/base-system/efivar/src/disk.h`
- **Purpose:** Disk helper interface.
- **Key symbols/config:** `is_partitioned()`, `make_hd_dn()`.
- **Dependencies:** internal visibility macros/types.
- **Integration role:** Exposes disk-derived DP node creation to other modules.
- **Risks / study notes:** Minimal surface; correctness is fully in `disk.c`.

## `sources/base-system/efivar/src/dp-acpi.c`
- **Purpose:** ACPI device-path formatting and ACPI node construction.
- **Key symbols/config:** `_format_acpi_dn`, `_format_acpi_hid_ex`, `efidp_make_acpi_hid`, `efidp_make_acpi_hid_ex`.
- **Dependencies:** DP type constants/structs, formatting helpers from `dp.h`.
- **Integration role:** Converts ACPI nodes to text and creates ACPI DP nodes for callers.
- **Risks / study notes:** Heavy subtype-specific parsing; malformed node-size math can propagate format errors.

## `sources/base-system/efivar/src/dp-hw.c`
- **Purpose:** Hardware DP node formatter/builders (PCI, EDD10, etc.).
- **Key symbols/config:** `_format_hw_dn`, `efidp_make_pci`, `efidp_make_edd10`, EDD10 GUID detection.
- **Dependencies:** DP core APIs and GUID compare helpers.
- **Integration role:** Hardware branch of device-path serialization/construction.
- **Risks / study notes:** Unknown subtype fallback hex-dumps raw payload, useful for forward compatibility but may hide semantic drift.

## `sources/base-system/efivar/src/dp-media.c`
- **Purpose:** Media DP formatting and constructors (File/HD and related media types).
- **Key symbols/config:** `_format_media_dn`, `efidp_make_file`, `efidp_make_hd`.
- **Dependencies:** UTF conversion (`utf8_to_ucs2`), GUID formatting, DP size helpers.
- **Integration role:** Core for EFI boot file path construction and textual round-trip visibility.
- **Risks / study notes:** Node-size arithmetic is safety-critical; malformed input can trigger failures.

## `sources/base-system/efivar/src/dp-message.c`
- **Purpose:** Message DP formatting/building (network/storage/bus message nodes).
- **Key symbols/config:** `_format_message_dn`, IPv4/IPv6 formatters, SAS/USB class helpers, `efidp_make_*` constructors.
- **Dependencies:** endian helpers, socket helpers, DP constants and structs.
- **Integration role:** Handles most transport/protocol device-path branches.
- **Risks / study notes:** Very broad switch surface; subtype mismatches are easy to introduce (notably `efidp_make_emmc()` uses `EFIDP_MSG_NVME` subtype).

## `sources/base-system/efivar/src/dp.c`
- **Purpose:** Core DP operations: duplicate, append, format, generic node creation.
- **Key symbols/config:** `efidp_append_path/node/instance`, `efidp_format_device_path`, `efidp_make_generic`, `end_entire`.
- **Dependencies:** Formatting helpers and DP traversal utilities (`efidp_next_node`, `efidp_size`, etc.).
- **Integration role:** Central glue for all DP subtype modules.
- **Risks / study notes:** `efidp_append_instance()` mutates input end-node subtype before copy (casts away const), which is surprising and can corrupt caller-owned memory.

## `sources/base-system/efivar/src/dp.h`
- **Purpose:** Shared DP formatting macros/helpers and formatter declarations.
- **Key symbols/config:** `format*` macro family, `format_guid`, `format_hex`, `format_ucs2`, formatter dispatch wrappers.
- **Dependencies:** `ucs2.h`, `efi_guid_to_str`, runtime error/log facilities.
- **Integration role:** Common output-layer utility used by all `dp-*.c` formatters.
- **Risks / study notes:** Macro-heavy style complicates debugging and type checking.

## `sources/base-system/efivar/src/efiboot.h`
- **Purpose:** Aggregating header for efiboot-facing users.
- **Key symbols/config:** Re-exports `efivar.h` and public `efivar/efiboot.h`.
- **Dependencies:** libefivar public headers.
- **Integration role:** Simplifies include surface for boot-variable clients.
- **Risks / study notes:** Thin wrapper; header coupling can increase rebuild scope.

## `sources/base-system/efivar/src/efiboot.pc.in`
- **Purpose:** pkg-config template for `efiboot`.
- **Key symbols/config:** `Libs: -lefiboot`, `Requires.private: efivar`, include path.
- **Dependencies:** Substitution vars (`@@PREFIX@@`, `@@VERSION@@`, etc.).
- **Integration role:** Downstream compile/link metadata.
- **Risks / study notes:** Incorrect private/public dep classification can break static/distro builds.

## `sources/base-system/efivar/src/efisec.h`
- **Purpose:** Umbrella header for security database tooling/library.
- **Key symbols/config:** Re-exports standard headers and efisec/efivar types/APIs; pulls in `esl-iter.h`, `secdb.h`, `x509.h`.
- **Dependencies:** Generated GUID header and public efisec headers.
- **Integration role:** Single include point for `efisecdb` and related security code.
- **Risks / study notes:** Broad include set increases compile coupling and possible macro namespace collisions.

## `sources/base-system/efivar/src/efisec.pc.in`
- **Purpose:** pkg-config template for `efisec`.
- **Key symbols/config:** `Libs: -lefivar -lefisec`, `Libs.private: -ldl`.
- **Dependencies:** pkg-config substitution pipeline.
- **Integration role:** Publishes link flags for consumers of security APIs.
- **Risks / study notes:** Ordering/visibility of `-lefivar` vs `-lefisec` matters for some linkers/static builds.

## `sources/base-system/efivar/src/efisecdb.c`
- **Purpose:** CLI tool to parse/dump/edit EFI signature databases.
- **Key symbols/config:** action queue (`action_t`), hash presets (`hash_params`), `parse_input_files`, add/remove/sort/dump flows.
- **Dependencies:** efisec library APIs (`efi_secdb_*`), GUID helpers, file readers, getopt.
- **Integration role:** Operational tool for db/dbx-like maintenance.
- **Risks / study notes:** Many side-effecting modes; malformed input and option-order interactions are key test areas.

## `sources/base-system/efivar/src/efivar.c`
- **Purpose:** CLI for listing/reading/writing/importing/exporting EFI variables.
- **Key symbols/config:** action bitmask (`ACTION_*`), `parse_name`, `show_variable_data`, `edit_variable`, import/export branches.
- **Dependencies:** libefivar APIs, mmap/file ops, getopt.
- **Integration role:** End-user administration utility for variable storage.
- **Risks / study notes:** Action-combination switch is dense; validation and default-action behavior should be regression-tested.

## `sources/base-system/efivar/src/efivar.h`
- **Purpose:** Internal umbrella header for core library build.
- **Key symbols/config:** Includes public `efivar/efivar.h` plus local internals (`compiler.h`, `guid.h`, `dp.h`, `gpt.h`, etc.).
- **Dependencies:** Most internal modules.
- **Integration role:** Shared compilation contract for library source files.
- **Risks / study notes:** Very broad include fan-in; change ripple is high.

## `sources/base-system/efivar/src/efivar.pc.in`
- **Purpose:** pkg-config template for core `efivar` library.
- **Key symbols/config:** `Libs: -lefivar`, `Libs.private: -ldl`, include path.
- **Dependencies:** install/version substitution.
- **Integration role:** Primary downstream integration metadata.
- **Risks / study notes:** `Libs.private` accuracy matters for static link users.

## `sources/base-system/efivar/src/efivar_endian.h`
- **Purpose:** Endian conversion macros abstracting LE/BE transforms.
- **Key symbols/config:** `cpu_to_le*`, `le*_to_cpu`, `cpu_to_be*`, `be*_to_cpu`.
- **Dependencies:** `<endian.h>`, compiler builtins.
- **Integration role:** Used across GPT/DP/GUID and protocol parsing.
- **Risks / study notes:** Assumes availability of GNU endian macros and bswap builtins.

## `sources/base-system/efivar/src/efivarfs.c`
- **Purpose:** `efivarfs` backend implementation for EFI variable operations.
- **Key symbols/config:** path management (`EFIVARFS_PATH`), immutable flag handling, get/set/del/enum ops, `efi_update_var_file`.
- **Dependencies:** Linux `efivarfs`, ioctls (`FS_IOC_*`), generic helpers.
- **Integration role:** Preferred runtime ops backend selected by `lib.c`.
- **Risks / study notes:** Linux-specific behavior and immutable-flag races are sensitive; `efivarfs_chmod_variable()` appears to always return `-1` even after successful `chmod`.

## `sources/base-system/efivar/src/error.c`
- **Purpose:** Thread-local error stack and logging/verbosity subsystem.
- **Key symbols/config:** `efi_error_set/get/clear/pop`, `efi_set_verbose`, `efi_get_logfile`, cookie-based debug sink.
- **Dependencies:** stdio, thread-local storage, optional Linux `getrandom`.
- **Integration role:** Cross-cutting diagnostics used by nearly all modules.
- **Risks / study notes:** Logging path differs on Android vs non-Android; thread-local lifecycle and destructor ordering matter.

## `sources/base-system/efivar/src/esl-iter.c`
- **Purpose:** Iterators over EFI signature lists/databases, including malformed-size correction mode.
- **Key symbols/config:** `esl_iter_*`, `esl_list_iter_*`, `esl_iter_next_with_size_correction`, bounds checks and ASN.1 sanity debug paths.
- **Dependencies:** efisec types, ASN.1 size helper, list layout assumptions.
- **Integration role:** Core parser primitive for `efisecdb` and secdb manipulation.
- **Risks / study notes:** Complex size/offset arithmetic over untrusted binary blobs; robust fuzzing target.

## `sources/base-system/efivar/src/esl-iter.h`
- **Purpose:** Public iterator API for ESL traversal.
- **Key symbols/config:** `esl_iter_status_t`, constructors/destructors, `esl_iter_next*`, `esd_get_esl_offset`.
- **Dependencies:** `efisec.h`.
- **Integration role:** API boundary for secure-db consumers.
- **Risks / study notes:** Caller must honor ownership/lifetime of returned pointers into input buffer.

## `sources/base-system/efivar/src/export.c`
- **Purpose:** Import/export of EFI variables in native and dmpstore formats with CRC validation.
- **Key symbols/config:** `efi_variable_import*`, `efi_variable_export*`, `efi_variable_alloc/free`, getters/setters/realize.
- **Dependencies:** CRC32 helpers, UTF conversions, core var APIs.
- **Integration role:** Serialization bridge used by CLI and automation workflows.
- **Risks / study notes:** Manual size arithmetic and mixed format compatibility logic are high-risk areas for overflow/validation bugs.

## `sources/base-system/efivar/src/fix_coverity.h`
- **Purpose:** Compatibility hacks to keep Coverity preprocessing/analysis working with modern glibc/GCC constructs.
- **Key symbols/config:** redefinitions around `_Float128`, GCC version probes, conditional header hacks.
- **Dependencies:** Coverity-specific predefined macros.
- **Integration role:** Build-analysis only shim included early by many sources.
- **Risks / study notes:** Fragile by design; compiler/toolchain upgrades can invalidate assumptions.

## `sources/base-system/efivar/src/generics.h`
- **Purpose:** Generic fallback variable ops (enumeration, append emulation) for non-efivarfs backends.
- **Key symbols/config:** `generic_get_next_variable_name`, `generic_append_variable`, static `DIR *dir`.
- **Dependencies:** filesystem iteration, high-level `efi_*` APIs.
- **Integration role:** Used by `lib.c` when backend lacks native append/enum behavior.
- **Risks / study notes:** Global static directory iterator is not thread-safe/reentrant.

## `sources/base-system/efivar/src/gpt.c`
- **Purpose:** GPT/PMBR validation and partition lookup.
- **Key symbols/config:** `find_valid_gpt`, `is_gpt_valid`, `_get_num_sectors`, `gpt_disk_get_partition_info`.
- **Dependencies:** disk ioctls/platform specifics, CRC32, endian helpers, GPT structs.
- **Integration role:** Partition metadata provider for HD() path node generation.
- **Risks / study notes:** Defensive checks are extensive but arithmetic/IO edge cases remain critical on unusual media.

## `sources/base-system/efivar/src/gpt.h`
- **Purpose:** GPT/MBR on-disk structure/types/constants and partition query declaration.
- **Key symbols/config:** `gpt_header`, `gpt_entry`, `legacy_mbr`, GUID constants for partition types.
- **Dependencies:** efivar type headers, compiler packing/visibility macros.
- **Integration role:** Shared contract for GPT parsing and disk integration modules.
- **Risks / study notes:** Packed structs and endian fields must match disk format exactly.

## `sources/base-system/efivar/src/guid.c`
- **Purpose:** GUID conversion and lookup utilities (text/name/symbol/id forms).
- **Key symbols/config:** `efi_guid_to_str/name/symbol/id_guid`, `efi_name_to_guid`, bsearch comparators.
- **Dependencies:** generated well-known GUID tables, `dlsym` fallback for symbols.
- **Integration role:** Core identity conversion used by CLIs, secdb, path formatters.
- **Risks / study notes:** Multiple resolution paths (name/text/symbol) can produce subtle behavior differences on invalid input.

## `sources/base-system/efivar/src/guid.h`
- **Purpose:** GUID formatting/parsing helpers and inline comparators.
- **Key symbols/config:** `GUID_FORMAT`, `text_to_guid`, `efi_guid_cmp_`, `struct efivar_guidname`.
- **Dependencies:** endian helpers and efivar types.
- **Integration role:** Low-level GUID primitive layer behind `guid.c` and many callers.
- **Risks / study notes:** Parsing is strict and fixed-format; trailing/brace variants are partially supported but easy to misuse.

## `sources/base-system/efivar/src/guids.txt`
- **Purpose:** Source-of-truth mapping for known GUIDs (UUID, symbol, description).
- **Key symbols/config:** tab-separated entries consumed by `makeguids`; includes sentinel `zzignore-this-guid`.
- **Dependencies:** build-time generator (`makeguids`) and symbol map checks.
- **Integration role:** Produces generated C/ASM/header GUID symbol artifacts.
- **Risks / study notes:** Mapping accuracy directly impacts runtime GUID-name/symbol features and ABI symbol exports.

## `sources/base-system/efivar/src/hexdump.h`
- **Purpose:** Inline hexdump formatting/printing helpers.
- **Key symbols/config:** `prepare_hex`, `prepare_text`, `vfhexdumpf`, `fhexdumpf`, `hexdump`.
- **Dependencies:** stdio/ctype/util helpers.
- **Integration role:** Debug/diagnostic support for binary buffers.
- **Risks / study notes:** Header-only inline code increases compile-time footprint; not performance-critical but widely includable.

## `sources/base-system/efivar/src/lib.c`
- **Purpose:** Core libefivar API dispatch to selected backend ops and symbol-versioned entry points.
- **Key symbols/config:** `ops` global, `libefivar_init` backend selection (`efivarfs_ops`, `vars_ops`, `default_ops`), versioned `_efi_set_variable*`.
- **Dependencies:** backend ops implementations and generic helpers.
- **Integration role:** Main API façade for all variable operations.
- **Risks / study notes:** Runtime backend choice via `LIBEFIVAR_OPS` is powerful but can mask environment issues if misconfigured.

## `sources/base-system/efivar/src/lib.h`
- **Purpose:** Internal structures and backend ops vtable definitions.
- **Key symbols/config:** `struct efi_variable`, `struct efi_var_operations`, extern backend ops.
- **Dependencies:** efivar types and POSIX types.
- **Integration role:** Internal ABI contract between API façade and backend implementations.
- **Risks / study notes:** Function-pointer table evolution must stay synchronized across all backends.

