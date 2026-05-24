# Research: sources/multimedia/sof/tools/rimage/src/include/rimage/ext_manifest_gen.h

Source group: `group-026161-ead495b6dad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/adsp_config.h`
- Purpose: Declares ADSP config lifecycle APIs for parsing external config into runtime image state.
- Important symbols/configuration: `adsp_parse_config(const char *file, struct image *image)`, `adsp_free(struct adsp *adsp)`.
- Dependencies: `<rimage/rimage.h>` for `struct image`/`struct adsp`, `<stdbool.h>`.
- Integration role: Entry point for platform/config selection before manifest/image generation.
- Risks: Header is minimal; validation rules, TOML/schema behavior, and ownership semantics are implementation-defined.
- Study notes: Follow callers of `adsp_parse_config()` to understand when `image->adsp` is considered fully initialized.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/cse.h`
- Purpose: Defines CSE partition directory wire formats and constructors used in firmware manifests.
- Important symbols/configuration: `CSE_HEADER_MAKER`, packed structs `CsePartitionDirHeader`, `_v2_5`, and `CsePartitionDirEntry`; creation APIs `ri_cse_create*`.
- Dependencies: `<stdint.h>`, forward `struct image`.
- Integration role: Supplies the CSE header block embedded at the beginning of manifest variants.
- Risks: Packed binary layout is strict; wrong field size/order/checksum variant breaks ME/CSE parsing.
- Study notes: Map each `ri_cse_create*` to corresponding manifest version (`v1.8` vs `v2.5`/ACE paths).

## `sources/multimedia/sof/tools/rimage/src/include/rimage/css.h`
- Purpose: Defines CSS (cryptographic manifest header) constants and structs for multiple firmware generations.
- Important symbols/configuration: RSA size constants (`MAN_RSA_*`), header versions (`MAN_CSS_HDR_VERSION*`), packed headers `css_header_v1_5`, `v1_8`, `v2_5`, and creator APIs `ri_css_*_hdr_create`.
- Dependencies: `<stdint.h>`, forward `struct image`; compile-time coupling to manifest structs via `MAN_CSS_MAN_SIZE_*`.
- Integration role: Cryptographic metadata container used before signing/verification and manifest assembly.
- Risks: Version-specific modulus/signature sizes differ (256 vs 384 bytes); mismatch causes invalid signatures.
- Study notes: Cross-check constant math with `manifest.h` offset macros and signing functions in `rimage.h`.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/elf.h`
- Purpose: Local ELF ABI definition header (32/64-bit types, constants, structs, relocation IDs).
- Important symbols/configuration: `EI_*`, `ET_*`, `EM_*`, `SHT_*`, `PT_*`, `DT_*`, `Elf32_*`/`Elf64_*` structs/macros.
- Dependencies: `<stdint.h>` only.
- Integration role: Foundational format definitions used by ELF parsing and module extraction code.
- Risks: Large compatibility surface; any divergence from expected toolchain ELF layout can cause parser bugs.
- Study notes: In this codebase, primary consumers appear 32-bit-oriented (`Elf32_*` in `elf_file.h`/`module.h`).

## `sources/multimedia/sof/tools/rimage/src/include/rimage/elf_file.h`
- Purpose: Declares a higher-level ELF file reader API with section/program access helpers.
- Important symbols/configuration: `struct elf_file`, `elf_section_header`, `elf_section`, `elf_strings`; APIs `elf_open`, `elf_section_*`, `elf_strings_*`, print/debug helpers.
- Dependencies: `<stddef.h>`, local `"elf.h"`; uses `FILE *` and ELF32 types.
- Integration role: Reusable I/O/parsing layer beneath module parsing and manifest population.
- Risks: API returns raw pointers and allocated names/data; ownership discipline (`elf_free`, `elf_section_free`, `elf_strings_free`) is critical.
- Study notes: Check error-code conventions across all getters/readers; they appear designed for robust caller-side propagation.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/ext_manifest_gen.h`
- Purpose: Declares generation of unsigned extended firmware metadata manifest.
- Important symbols/configuration: `EXT_MAN_DATA_SECTION` (`".fw_metadata"`), `ext_man_write`, `ext_man_write_cavs_25`.
- Dependencies: `<rimage/rimage.h>`.
- Integration role: Pulls compile-time metadata from firmware ELF section into host-readable extended manifest output.
- Risks: Extended manifest is explicitly unsigned; integrity must rely on higher-level trust boundaries.
- Study notes: Comments document forward/backward compatibility contract (header length, element-size skipping).

## `sources/multimedia/sof/tools/rimage/src/include/rimage/file_utils.h`
- Purpose: Declares utility helpers for file error reporting, filename derivation, and file size querying.
- Important symbols/configuration: `file_error`, `create_file_name`, `get_file_size`.
- Dependencies: `<stddef.h>`; prototypes use `FILE *`.
- Integration role: Shared low-level helpers to reduce duplicated file I/O boilerplate across rimage tools.
- Risks: Header does not include `<stdio.h>` while using `FILE`; relies on include order or transitive includes.
- Study notes: Verify consistent error code semantics and extension-handling edge cases in implementation.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/hash.h`
- Purpose: OpenSSL EVP-based hashing abstraction with stateful context and one-shot helpers.
- Important symbols/configuration: `enum hash_state`, `struct hash_context`, init/update/finalize/get APIs, SHA-256/SHA-384 convenience functions.
- Dependencies: OpenSSL headers (`conf.h`, `evp.h`, `err.h`), `<stdint.h>`.
- Integration role: Used for manifest/component digest computation feeding platform auth/signature metadata.
- Risks: Misordered API use is guarded by state machine, but callers must still check returned error paths.
- Study notes: `digest` buffer is fixed `EVP_MAX_MD_SIZE`; output helpers must respect `digest_length`.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/manifest.h`
- Purpose: Central manifest layout definition for multiple SOF platform generations and write entry points.
- Important symbols/configuration: `manifest_module`, many offset macros (`MAN_*_OFFSET`, padding sizes), packed manifest structs (`fw_image_manifest_v1_5`, `v1_8`, `v2_5`, `ace_v1_5`), writer APIs `man_write_fw_*`.
- Dependencies: `<rimage/sof/user/manifest.h>`, `<rimage/css.h>`, `<rimage/cse.h>`, `<rimage/plat_auth.h>`, `<rimage/module.h>`.
- Integration role: Bridges ELF/module data, crypto/auth blocks, and platform-specific binary layout constraints.
- Risks: Heavy macro arithmetic and struct packing; offset drift is a high-risk regression point for boot/auth.
- Study notes: This file encodes authoritative binary layout contract; validate with static assertions/tests in implementation.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/misc_utils.h`
- Purpose: Small generic helpers for alignment math, byte swapping, and enum/flag pretty-printing.
- Important symbols/configuration: `DIV_ROUND_UP`, `ALIGN_UP`, `bytes_swap`, `name_val`, `NAME_VAL_ENTRY`, `print_enum`, `print_flags`.
- Dependencies: `<stdint.h>`.
- Integration role: Shared utility primitives used by parsers, dump tools, and binary emitters.
- Risks: `ALIGN_UP` assumes power-of-two alignment for bitmask behavior.
- Study notes: `name_val` tables plus `print_flags` are likely used for debug readability in ELF/module dumps.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/module.h`
- Purpose: Defines module-level abstraction over ELF sections plus section classification and output helpers.
- Important symbols/configuration: `enum module_section_type`, `module_section`, `module_sections_info`, `module`; APIs `module_open`, `module_parse_sections`, `module_write_section`, `modules_validate`, `uncache_to_cache`.
- Dependencies: `<rimage/elf_file.h>`, standard integer/bool/stdio.
- Integration role: Core stage converting raw ELF into ordered text/data/bss regions with platform memory alias handling.
- Risks: Cached/uncached address conversion and detached/ROM section handling are platform-sensitive and easy to mis-handle.
- Study notes: Review how `ignore_detached` and overlap validation (`modules_validate`) interact with multi-module images.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/plat_auth.h`
- Purpose: Defines platform authentication extension structures (signed package + partition info) and creation APIs.
- Important symbols/configuration: SHA length constants, extension type IDs, packed structs for v1.8/v2.5/ACE variants, `info_ext_0x16`, creators `ri_plat_ext_data_create*`, metadata creators `ri_adsp_meta_data_create_*`.
- Dependencies: `<stdint.h>`, forward `struct image`.
- Integration role: Carries hashes/metadata consumed by platform authentication/boot flow and included in manifest layout.
- Risks: Version-dependent hash sizes/field semantics (`hash_algo`, module formats) must match CSS/signature pipeline exactly.
- Study notes: Correlate ext type IDs and lengths with `manifest.h` offset math and firmware generation path selection.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/rimage.h`
- Purpose: Top-level rimage context and public API for build/sign/verify/resign workflows.
- Important symbols/configuration: `struct image`, `struct adsp`, memory model structs (`memory_zone`, `memory_alias`, `memory_config`), manifest/module config structs, signing and verification APIs `ri_manifest_sign_*`, `pkcs_v1_5_*`, `verify_image`, `resign_image`.
- Dependencies: `<rimage/manifest.h>`, `<rimage/cavs/cavs_ext_manifest.h>`, `<rimage/sof/kernel/fw.h>`.
- Integration role: Central orchestrator state passed across parsing, manifest generation, hash/sign, and output writing phases.
- Risks: `struct image` is large mutable shared state; lifecycle/order bugs can propagate broadly.
- Study notes: Function-pointer strategy in `struct adsp` is key to per-platform behavior dispatch.

## `sources/multimedia/sof/tools/rimage/src/include/rimage/toml_utils.h`
- Purpose: Declares TOML parsing helpers with strict parse accounting and typed extraction utilities.
- Important symbols/configuration: `struct parse_ctx` counters, error helpers (`log_err`, `err_*`), key parsers (`parse_uint*`, `parse_printable_key`, `parse_str_key`), `assert_everything_parsed`, `parse_version`, `parse_uuid`.
- Dependencies: `"toml.h"`, `<stdint.h>`, `<stdio.h>`, `<stdarg.h>`.
- Integration role: Supports robust config ingestion (likely ADSP/image manifests) with explicit “nothing left unparsed” checks.
- Risks: `parse_uuid` notes architecture-dependent endianness; portability caveat is explicit.
- Study notes: Counter-based context (`key_cnt/table_cnt/array_cnt`) indicates deliberate schema-strict parsing philosophy.

