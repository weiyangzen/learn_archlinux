# Research: sources/base-system/systemd/src/fundamental/confidential-virt.h

Source group: `group-008640-cedcc3f49ab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/fundamental/assert-util.h`
- **Purpose:** Central assertion layer for both normal userspace and `SD_BOOT` EFI builds.
- **Important symbols/config:** `assert`, `assert_se`, `assert_not_reached`, `ASSERT_PTR`, `ASSERT_NONNEG`, `POINTER_MAY_BE_NULL`, `SIZEOF`; `NDEBUG`, `SD_BOOT`, `__COVERITY__` branches.
- **Dependencies:** `macro.h`; in non-boot path relies on `log_assert_failed*()` implementations.
- **Integration role:** Gives consistent failure behavior, side-effect-preserving assertions (`assert_se`), and static-analysis workarounds used broadly across foundational helpers.
- **Risks/study notes:** `NDEBUG` maps assertions to `__builtin_unreachable()` (can turn violated assumptions into UB); macro-heavy APIs require side-effect awareness.

## FILE: `sources/base-system/systemd/src/fundamental/bootspec.c`
- **Purpose:** Chooses display name/version/sort-key for boot entries from os-release-like fields.
- **Important symbols/config:** `bootspec_pick_name_version_sort_key()`; precedence: `PRETTY_NAME` > `IMAGE_ID+IMAGE_VERSION` > `NAME+VERSION` > `ID+VERSION_ID`, fallback version `BUILD_ID`.
- **Dependencies:** `bootspec.h`, `sd_char` string model.
- **Integration role:** Shared policy for boot menu labeling and stable ordering key derivation.
- **Risks/study notes:** Returns `false` when no usable name exists; sort key may be `NULL`, so callers must handle fallback ordering.

## FILE: `sources/base-system/systemd/src/fundamental/bootspec.h`
- **Purpose:** Public declaration for bootspec name/version/sort-key selection.
- **Important symbols/config:** `bootspec_pick_name_version_sort_key(...)`.
- **Dependencies:** `string-util.h` (`sd_char` portability across EFI/userspace).
- **Integration role:** Small API boundary consumed by boot entry parsing/display code.
- **Risks/study notes:** Output pointers are optional (`ret_*` nullable), so call sites must check what they requested.

## FILE: `sources/base-system/systemd/src/fundamental/chid.c`
- **Purpose:** Computes CHIDs (hardware IDs) from SMBIOS/EDID fields using SHA-1 namespace hashing.
- **Important symbols/config:** `get_chid()`, `chid_calculate()`, `chid_smbios_table[CHID_TYPES_MAX]`, `EXTRA_CHID_BASE` entries; UUID version/variant bits set after hash.
- **Dependencies:** `chid.h`, `sha1.h`, `memory-util.h`, `macro.h`; boot/non-boot string/endian includes differ.
- **Integration role:** Produces deterministic per-device IDs used by firmware/update ecosystems (notably fwupd-style HWID semantics).
- **Risks/study notes:** Any missing required field yields zero GUID for that CHID type; endianness conversion is critical; “extra” CHIDs are explicitly non-stable.

## FILE: `sources/base-system/systemd/src/fundamental/chid.h`
- **Purpose:** Defines CHID field enum/table/API.
- **Important symbols/config:** `ChidSmbiosFields`, `CHID_TYPES_MAX=18`, `EXTRA_CHID_BASE=15`, `chid_smbios_table`, `chid_calculate()`.
- **Dependencies:** `efi.h`, optional `<uchar.h>` when not `SD_BOOT`.
- **Integration role:** Contract between SMBIOS/EDID data collection and CHID generation logic.
- **Risks/study notes:** Enum order is part of bitmask semantics; changing it is a compatibility break.

## FILE: `sources/base-system/systemd/src/fundamental/cleanup-util.h`
- **Purpose:** Macro toolkit for `_cleanup_`-style RAII in C and array cleanup patterns.
- **Important symbols/config:** `DEFINE_TRIVIAL_*` macros, `DEFINE_POINTER_ARRAY_*`, `ArrayCleanup`, `CLEANUP_ARRAY`, `ElementsCleanup`, `CLEANUP_ELEMENTS`.
- **Dependencies:** `assert-util.h`, plus `macro.h` features (`_cleanup_`, `FOREACH_ARRAY`, `CONCATENATE`, `UNIQ`).
- **Integration role:** Reduces leak/error-path boilerplate across fundamental and higher layers.
- **Risks/study notes:** Function-pointer casting in cleanup macros must match expected signatures; ownership semantics (free vs clear) must be chosen correctly.

## FILE: `sources/base-system/systemd/src/fundamental/confidential-virt.h`
- **Purpose:** Constant definitions for confidential VM detection (SEV/SNP/TDX/Hyper-V isolation).
- **Important symbols/config:** CPUID leaves, MSR numbers, vendor signatures, feature bits (`CPUID_FEATURE_HYPERVISOR`, isolation type values).
- **Dependencies:** `<stdint.h>` only.
- **Integration role:** Shared low-level vocabulary used by runtime/boot detection logic; comment requires parity with EFI `vmm.c`.
- **Risks/study notes:** Incorrect constants or drift from EFI copy can mis-detect platform security mode.

## FILE: `sources/base-system/systemd/src/fundamental/edid.c`
- **Purpose:** Parses EDID header and derives compact panel ID string.
- **Important symbols/config:** `edid_parse_blob()`, `edid_get_panel_id()`, `EDID_FIXED_HEADER_PATTERN`.
- **Dependencies:** `edid.h`, `efivars.h` (for `EINVAL`), endian conversion helpers.
- **Integration role:** Supplies display panel identity data (also used as CHID input via `CHID_EDID_PANEL` path).
- **Risks/study notes:** Validation is minimal (size + header pattern); no checksum/extension validation here; manufacturer letter decoding rejects invalid 5-bit values.

## FILE: `sources/base-system/systemd/src/fundamental/edid.h`
- **Purpose:** EDID v1.4 header struct and parser API.
- **Important symbols/config:** `_packed_ EdidHeader`, `edid_parse_blob()`, `edid_get_panel_id()`.
- **Dependencies:** SD_BOOT-specific or libc types, plus `macro.h`.
- **Integration role:** Defines canonical wire-layout structure consumed by EDID parser and downstream identity logic.
- **Risks/study notes:** Packed struct avoids padding but assumes callers treat on-wire endianness via parser, not direct field use.

## FILE: `sources/base-system/systemd/src/fundamental/efi.h`
- **Purpose:** EFI data structures and GUID helpers for both EFI and userspace contexts.
- **Important symbols/config:** `EFI_GUID`, signature list/cert structs, `EFI_TIME`, `GUID_DEF`, `MAKE_GUID_PTR`, standard GUID constants.
- **Dependencies:** `<stdint.h>`; non-boot adds `efi_guid_equal()` with `memcmp`.
- **Integration role:** Common ABI types used by EFI variable parsing, secure boot metadata, signature handling.
- **Risks/study notes:** Struct layout must stay ABI-compatible with UEFI definitions; GUID endianness semantics are subtle when serialized.

## FILE: `sources/base-system/systemd/src/fundamental/efivars.c`
- **Purpose:** Secure Boot mode string mapping and state decoding.
- **Important symbols/config:** `secure_boot_mode_to_string()`, `decode_secure_boot_mode(...)`, static lookup table.
- **Dependencies:** `efivars.h`.
- **Integration role:** Converts raw firmware/shim flags into normalized mode enum for reporting/policy.
- **Risks/study notes:** Unrecognized flag combinations collapse to `SECURE_BOOT_UNKNOWN`; assumptions encode UEFI/shim behavior quirks.

## FILE: `sources/base-system/systemd/src/fundamental/efivars.h`
- **Purpose:** EFI loader/stub feature bit definitions and secure boot mode enum/API.
- **Important symbols/config:** `EFI_LOADER_FEATURE_*`, `EFI_STUB_FEATURE_*`, `SecureBootMode`.
- **Dependencies:** `string-util.h`; `EINVAL` portability handling for boot builds.
- **Integration role:** Shared contract for feature negotiation via EFI variables and secure boot status presentation.
- **Risks/study notes:** Bit positions are externally visible protocol; renumbering breaks compatibility.

## FILE: `sources/base-system/systemd/src/fundamental/iovec-util.h`
- **Purpose:** `iovec` convenience helpers, including EFI fallback `struct iovec`.
- **Important symbols/config:** `IOVEC_MAKE`, `iovec_shift/inc`, `iovec_done`, `iovec_done_many_and_free`, `iovec_is_set/valid`.
- **Dependencies:** `assert-util.h`, `macro.h`; non-boot includes `<sys/uio.h>`.
- **Integration role:** Standardized scatter/gather buffer manipulation in shared code.
- **Risks/study notes:** `iovec_done*` assume ownership of `iov_base`; mixing borrowed/owned buffers can cause invalid frees.

## FILE: `sources/base-system/systemd/src/fundamental/logarithm.h`
- **Purpose:** Fast bit-level log/popcount/ctz utilities with compile-time and runtime variants.
- **Important symbols/config:** `LOG2ULL`, `log2u64`, `u32ctz`, `popcount`, `log2u_round_up`.
- **Dependencies:** `<stdint.h>`, compiler builtins.
- **Integration role:** Used for sizing/alignment/math decisions without libm.
- **Risks/study notes:** Defines `log2(0)=0` by policy (non-math); relies on specific builtin/type-size assumptions.

## FILE: `sources/base-system/systemd/src/fundamental/macro.h`
- **Purpose:** Core macro/attribute/utilities header for the whole foundational layer.
- **Important symbols/config:** warning push/pop macros, attribute shorthands, `assert_cc`, `MAX/MIN/...`, overflow-safe arithmetic, `IN_SET`, `TAKE_*`, `FOREACH_ARRAY`, `PROJECT_FILE`.
- **Dependencies:** standard C headers and compile-time feature macros (`HAVE_ATTRIBUTE_*`, warning probes, etc.).
- **Integration role:** Central compatibility and ergonomics layer enabling terse, type-aware systemd C style.
- **Risks/study notes:** Heavy GNU/C extension use (`typeof`, statement expressions, `_Generic`, builtins) ties portability to GCC/Clang-like compilers.

## FILE: `sources/base-system/systemd/src/fundamental/memory-util.c`
- **Purpose:** Implements byte-pattern buffer check utility.
- **Important symbols/config:** `memeqbyte()`.
- **Dependencies:** `memory-util.h`.
- **Integration role:** Shared primitive for “all bytes equal X” checks (`memeqzero` wrapper in header).
- **Risks/study notes:** Optimized logic depends on initial 16-byte scan + `memcmp` overlap behavior assumptions that are valid for this pattern.

## FILE: `sources/base-system/systemd/src/fundamental/memory-util.h`
- **Purpose:** Memory zeroing, secure erase helpers, alignment helpers, and equality helpers.
- **Important symbols/config:** `memzero`, `explicit_bzero_safe`, `CLEANUP_ERASE`, `CLEANUP_ERASE_PTR`, `ALIGN_*`, `CAST_ALIGN_PTR`, `memeqbyte/memeqzero`.
- **Dependencies:** `assert-util.h`, `macro.h`; `efi-string.h` vs `<string.h>` by `SD_BOOT`.
- **Integration role:** Foundation for safe cleanup of sensitive buffers and pointer/alignment correctness checks.
- **Risks/study notes:** `CLEANUP_ERASE_PTR` depends on pointer lifetime discipline; alignment helpers return sentinel max on overflow instead of trapping.

## FILE: `sources/base-system/systemd/src/fundamental/meson.build`
- **Purpose:** Declares fundamental module include dir and source list for build.
- **Important symbols/config:** `fundamental_include`, `fundamental_sources`, `sources += fundamental_sources`.
- **Dependencies:** Meson build graph.
- **Integration role:** Pulls these foundational units into larger compilation.
- **Risks/study notes:** Missing file entries silently exclude code; includes header (`iovec-util.h`) in source list, which is intentional for dependency tracking but unusual.

## FILE: `sources/base-system/systemd/src/fundamental/sbat.h`
- **Purpose:** SBAT section text and declaration macros for boot/stub binaries.
- **Important symbols/config:** `SBAT_MAGIC`, `SBAT_BOOT_SECTION_TEXT`, `SBAT_STUB_SECTION_TEXT`, `DECLARE_SBAT*`; gated by `SBAT_DISTRO`.
- **Dependencies:** `version.h`, macros from `macro.h` (`DECLARE_NOALLOC_SECTION*`).
- **Integration role:** Embeds revocation metadata (`.sbat`) in PE images.
- **Risks/study notes:** Entire feature compiles to no-op when distro SBAT macros absent; SBAT format correctness is externally enforced by shim tooling.

## FILE: `sources/base-system/systemd/src/fundamental/sha1.c`
- **Purpose:** Streaming SHA-1 implementation adapted for systemd usage.
- **Important symbols/config:** `sha1_init_ctx`, `sha1_process_bytes`, `sha1_finish_ctx`, unrolled round macros `R0..R4`.
- **Dependencies:** `memory-util.h`, `sha1.h`; `efi-string.h` or `<string.h>`.
- **Integration role:** Used for CHID generation and other non-collision-resistant identity hashing tasks.
- **Risks/study notes:** SHA-1 is cryptographically broken for collision resistance; code comments include endian caveat (`blk0` FIXME).

## FILE: `sources/base-system/systemd/src/fundamental/sha1.h`
- **Purpose:** Public API/types for SHA-1 context-based hashing.
- **Important symbols/config:** `SHA1_DIGEST_SIZE`, `struct sha1_ctx`, init/process/final functions.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`.
- **Integration role:** API boundary consumed by CHID and potential legacy hashing paths.
- **Risks/study notes:** Caller must provide output buffer size 20 and respect context lifecycle.

## FILE: `sources/base-system/systemd/src/fundamental/sha256.c`
- **Purpose:** Streaming SHA-256 implementation (glibc-derived) plus one-shot helper.
- **Important symbols/config:** `sha256_init_ctx`, `sha256_process_bytes`, `sha256_finish_ctx`, `sha256_direct`, FIPS constants `K[64]`.
- **Dependencies:** `assert-util.h`, `memory-util.h`, `sha256.h`, `unaligned.h`.
- **Integration role:** Core stronger digest primitive for integrity measurements/signature-adjacent workflows.
- **Risks/study notes:** Context is not explicitly wiped in `finish`; callers handling secrets may need explicit erasure policy.

## FILE: `sources/base-system/systemd/src/fundamental/sha256.h`
- **Purpose:** SHA-256 context definition and API declarations.
- **Important symbols/config:** `SHA256_DIGEST_SIZE`, `struct sha256_ctx`, `sha256_process_bytes_and_size`, `SHA256_DIRECT`.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`.
- **Integration role:** Standard digest interface used by fundamental/boot code needing SHA-256.
- **Risks/study notes:** `sha256_process_bytes_and_size` hashes `size_t` in native representation (endianness/width dependent), suitable only for same-format verifier contracts.

## FILE: `sources/base-system/systemd/src/fundamental/string-table.h`
- **Purpose:** Macros to declare enum↔string lookup function prototypes.
- **Important symbols/config:** `DECLARE_STRING_TABLE_LOOKUP*` family.
- **Dependencies:** `macro.h` (attributes like `_const_`, `_pure_`).
- **Integration role:** Consistent pattern across many modules for string mapping APIs.
- **Risks/study notes:** Declaration-only; requires matching definitions and sentinel/invalid handling policy per table.

## FILE: `sources/base-system/systemd/src/fundamental/string-util.c`
- **Purpose:** Implements prefix/suffix helpers and improved version string comparator.
- **Important symbols/config:** `startswith*`, `endswith*`, `strverscmp_improved()`.
- **Dependencies:** `macro.h`, `string-util.h`.
- **Integration role:** Shared string primitives across parser, boot menu, and version ordering code.
- **Risks/study notes:** `strverscmp_improved` semantics intentionally differ from glibc/rpm edge cases; callers must rely on this specific ordering model.

## FILE: `sources/base-system/systemd/src/fundamental/string-util.h`
- **Purpose:** Cross-environment string utility API and constants (`sd_char` abstraction for UTF-16 EFI vs char userspace).
- **Important symbols/config:** char classes (`HEXDIGITS`, etc.), `STR_C`, `startswith/endswith` wrappers, `strempty`, ASCII helpers, `memory_startswith`.
- **Dependencies:** `assert-util.h`, `macro.h`, plus EFI/libc string headers by `SD_BOOT`.
- **Integration role:** Unifies string handling across EFI and userspace builds.
- **Risks/study notes:** Macro remapping of libc string functions under `SD_BOOT` can surprise code readers; `ascii_*` deliberately locale-independent.

## FILE: `sources/base-system/systemd/src/fundamental/strv.h`
- **Purpose:** Minimal helpers for NULL-terminated string-vector iteration/emptiness.
- **Important symbols/config:** `STRV_FOREACH`, `strv_isempty`.
- **Dependencies:** `macro.h`, `string-util.h`.
- **Integration role:** Ubiquitous convenience for `sd_char**` argument lists/config lists.
- **Risks/study notes:** Requires proper NULL terminator; malformed arrays can overrun iteration.

## FILE: `sources/base-system/systemd/src/fundamental/tpm2-pcr.h`
- **Purpose:** Canonical PCR indices and event-tag constants used by sd-boot/sd-stub measurements.
- **Important symbols/config:** `TPM2_PCR_*` enum-like constants, `*_EVENT_TAG_ID` values.
- **Dependencies:** none beyond integer macros.
- **Integration role:** Shared measurement contract between boot components and policy tooling.
- **Risks/study notes:** Constants are security-significant protocol values; accidental changes break attestation expectations.

## FILE: `sources/base-system/systemd/src/fundamental/uki.c`
- **Purpose:** Defines canonical PE section-name table for Unified Kernel Image handling.
- **Important symbols/config:** `unified_sections[_UNIFIED_SECTION_MAX + 1]` ordered map.
- **Dependencies:** `uki.h`.
- **Integration role:** Drives section lookup and measurement-order-sensitive behavior in UKI tooling/runtime.
- **Risks/study notes:** Comments flag PE executable section-name length limit (8 chars) and ordering sensitivity.

## FILE: `sources/base-system/systemd/src/fundamental/uki.h`
- **Purpose:** UKI section enum/order policy, measurement filter, and native machine-type macro.
- **Important symbols/config:** `UnifiedSection`, `unified_section_measure()`, `UNIFIED_PROFILES_MAX`, `_IMAGE_FILE_MACHINE_NATIVE`.
- **Dependencies:** `<stdbool.h>`.
- **Integration role:** Encodes canonical PCR-11 measurement order contract and architecture tagging.
- **Risks/study notes:** Reordering enum entries would alter measurement semantics; `UNIFIED_SECTION_PCRSIG` intentionally excluded from measurement.

## FILE: `sources/base-system/systemd/src/fundamental/unaligned.h`
- **Purpose:** Safe-ish unaligned native-endian read/write helpers via packed alias structs.
- **Important symbols/config:** `unaligned_read_ne16/32/64`, `unaligned_write_ne16/32/64`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Used by hash/serialization code paths to avoid undefined behavior from raw casts on strict-alignment targets.
- **Risks/study notes:** Functions are native-endian (`ne`), not little/big-endian conversion helpers; callers must convert explicitly when required.

