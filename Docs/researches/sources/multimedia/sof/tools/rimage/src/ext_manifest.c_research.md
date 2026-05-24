# Research: sources/multimedia/sof/tools/rimage/src/ext_manifest.c

Source group: `group-026160-5286e427273b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/rimage/src/adsp_config.c`
- **Purpose:** TOML-to-`struct adsp` parser and manifest template builder for multiple manifest formats (`1.0`, `1.5`, `1.8`, `2.5`, `3.0/ACE`).
- **Important symbols/config:** `find_config_parser()`, `parse_adsp_config_v*()`, `parse_adsp()`, `parse_cse*()`, `parse_css*()`, `parse_signed_pkg*()`, `parse_module()`, `zone_name_to_idx()`.
- **Dependencies:** `toml` API, `toml_utils` parse helpers, manifest/cse/css structs, writer/verifier function pointers from `manifest.c`/`ext_manifest.c`.
- **Integration role:** Initializes `image->adsp` with parsed templates and assigns `write_firmware`, `write_firmware_meu`, `verify_firmware`, optional ext-man writer.
- **Risks:** `parse_partition_info_ext()` repeatedly writes `out->vcn` from different keys (likely bug); partial parse error paths call `err_key_parse()` without returning; array shape assumptions (`pin`, `mod_cfg`) can silently truncate semantics; cleanup in `adsp_free()` is shallow (likely leaks nested allocations like module arrays/pins and ACE manifest).
- **Study notes:** Very strict `assert_everything_parsed()` behavior; good for schema drift detection but brittle for forward-compatible TOML.

### `sources/multimedia/sof/tools/rimage/src/cse.c`
- **Purpose:** Finalizes CSE partition directory fields after image layout is known.
- **Important symbols/config:** `ri_cse_create()`, `ri_cse_create_v2_5()`, `ri_cse_create_ace_v1_5()`, internal `crc32()`.
- **Dependencies:** Manifest offsets/constants (`MAN_META_EXT_OFFSET_*`, `MAN_DESC_OFFSET_V1_8`, `MAN_CSE_PARTS`) and in-memory firmware image buffer.
- **Integration role:** Called late in `man_write_fw_*()` flows to patch partition length and checksum.
- **Risks:** Hardcoded entry index `cse_entry[2]` and fixed part count assumptions; easy to break if partition layout changes.
- **Study notes:** v1.8 uses 8-bit BSD-style checksum; v2.5/ACE use CRC-32/ISO-HDLC profile.

### `sources/multimedia/sof/tools/rimage/src/css.c`
- **Purpose:** Populates CSS build-date field for manifest versions.
- **Important symbols/config:** `ri_css_v1_5_hdr_create()`, `ri_css_v1_8_hdr_create()`, `ri_css_v2_5_hdr_create()`.
- **Dependencies:** `gettimeofday()`, `localtime()`, CSS header offsets per manifest version.
- **Integration role:** Called during manifest finalization before signing.
- **Risks:** Encodes into `css->date` via OR (expects zero-initialized struct); modifies `struct tm` returned by `localtime()`; date print uses zero-based month before adjustment.
- **Study notes:** Date stored as nibble-packed decimal digits (YYYYMMDD).

### `sources/multimedia/sof/tools/rimage/src/elf_file.c`
- **Purpose:** ELF32 file loader/parser with section/program/header access helpers.
- **Important symbols/config:** `elf_open()`, `elf_header_read()`, `elf_section_headers_read()`, `elf_program_headers_read()`, `elf_section_read*()`, `elf_strings_*()`.
- **Dependencies:** ELF structs/macros, `file_utils.c`, `misc_utils.c`.
- **Integration role:** Foundation for module parsing (`module.c`), metadata extraction (`.module`, `.fw_metadata`).
- **Risks:** ELF magic/class check is minimal (not a full ELF-ident validation); relies on dynamic allocations for names/sections/programs with many failure edges.
- **Study notes:** Good offset/size boundary checks reduce malformed-file risk.

### `sources/multimedia/sof/tools/rimage/src/ext_manifest.c`
- **Purpose:** Builds standalone extended manifest (`.xman`) either from `.fw_metadata` section or CAVS2.5 module config structures.
- **Important symbols/config:** `ext_man_write()`, `ext_man_write_cavs_25()`, `ext_man_validate()`, `ext_man_template`.
- **Dependencies:** `elf_file` APIs, ext-man/kernel structs, `create_file_name()`.
- **Integration role:** Optional post-build artifact via `-e`, or platform-specific ext-man writer callback.
- **Risks:** Layout assumptions on ext-man element headers; writing path depends on first non-bootloader module containing expected section.
- **Study notes:** `ext_man_validate()` enforces element-size alignment and full coverage of section bytes.

### `sources/multimedia/sof/tools/rimage/src/file_simple.c`
- **Purpose:** Legacy/simple firmware writer (block-based) used for older manifest mode.
- **Important symbols/config:** `simple_write_firmware()`, `simple_write_module()`, `write_block()`, `get_mem_zone_type()`.
- **Dependencies:** ADSP memory map from config, module section readers/writers.
- **Integration role:** Assigned as `adsp->write_firmware` in config v1.0 path.
- **Risks:** Global `block_idx` static state; strict zone-fit logic fails on any section not fully inside configured zone; relocation mode writes full ELF blob into DRAM block.
- **Study notes:** Per-block padding aligns block payloads to 4 bytes.

### `sources/multimedia/sof/tools/rimage/src/file_utils.c`
- **Purpose:** Shared file/error utilities.
- **Important symbols/config:** `file_error()`, `create_file_name()`, `get_file_size()`.
- **Dependencies:** `errno`, stdio/syscalls.
- **Integration role:** Used across nearly all writer/parser modules.
- **Risks:** `create_file_name()` unconditionally `unlink()`s destination.
- **Study notes:** Standardized negative-errno return pattern.

### `sources/multimedia/sof/tools/rimage/src/hash.c`
- **Purpose:** Thin OpenSSL digest wrapper with state tracking and old-OpenSSL compatibility.
- **Important symbols/config:** `hash_init/update/finalize/get_digest`, `hash_sha256*`, `hash_sha384*`, `hash_single()`.
- **Dependencies:** OpenSSL EVP, internal `hash_context` state machine.
- **Integration role:** Module hash generation, metadata hash generation, signing/verification preimage digests.
- **Risks:** `hash_single()` checks `output_len > algo_size` instead of `<`; this looks inverted and may permit buffer-overwrite risk if caller passes too-small buffer.
- **Study notes:** Code is assert-heavy and assumes correct API ordering.

### `sources/multimedia/sof/tools/rimage/src/manifest.c`
- **Purpose:** Core firmware image assembly pipeline: copy templates, place modules, compute hashes, sign, emit output variants (`.met`, `.uns`, `.rom`).
- **Important symbols/config:** `man_write_fw_v1_5/v1_8/v2_5/ace`, `man_write_fw_meu_*`, `man_create_modules()`, `man_create_modules_in_config()`, `man_hash_modules()`, `verify_image()`, `resign_image()`.
- **Dependencies:** `module.c`, `css.c`, `cse.c`, `plat_auth.c`, `pkcs1_5.c`, `hash.c`, file utilities and many manifest constants.
- **Integration role:** Main build/verify/resign engine invoked via function pointers chosen in `adsp_config.c`.
- **Risks:** `verify_image()` returns `0` unconditionally at end (likely swallows real errors); many hardcoded offsets and version-specific assumptions; some TODO/fixme markers indicate incomplete modeling.
- **Study notes:** Distinguishes relocatable/loadable-module behavior and supports TOML-provided module config overlays.

### `sources/multimedia/sof/tools/rimage/src/misc_utils.c`
- **Purpose:** Byte-order helper and enum/flag pretty printers.
- **Important symbols/config:** `bytes_swap()`, `print_enum()`, `print_flags()`.
- **Dependencies:** stdio only.
- **Integration role:** Used in signing/hash output formatting and ELF debug dumps.
- **Risks:** Minimal input validation; mostly utility-grade.
- **Study notes:** `bytes_swap()` is used to match manifest endianness/storage conventions for signatures/hashes.

### `sources/multimedia/sof/tools/rimage/src/module.c`
- **Purpose:** Converts ELF sections into internal module layout (text/data/bss), computes ranges, handles aliasing/detached/ROM rules, validates overlap.
- **Important symbols/config:** `module_open()`, `module_parse_sections()`, `modules_validate()`, `uncache_to_cache()`, `module_read/write_*()`.
- **Dependencies:** ELF reader, memory config/aliases, manifest constants.
- **Integration role:** Input module ingestion step before any firmware writer runs.
- **Risks:** `module_close()` does not free `module->sections` (likely leak); detached/ROM handling can hide sections from output by design; physical-address mapping falls back to virtual if no PT_LOAD mapping found.
- **Study notes:** Overlap detection is pairwise across modules and skips detached sections intentionally.

### `sources/multimedia/sof/tools/rimage/src/pkcs1_5.c`
- **Purpose:** Manifest signing and verification across format versions and OpenSSL generations (PKCS#1 v1.5 for older formats, RSA-PSS for v2.5/ACE).
- **Important symbols/config:** `ri_manifest_sign_*()`, `ri_manifest_verify_*()`, `pkcs_v1_5_sign/verify_man_*()`, `rimage_sign()/rimage_verify()` compatibility branches.
- **Dependencies:** OpenSSL EVP/RSA APIs, hash wrappers, manifest layout constants.
- **Integration role:** Cryptographic sealing and validation stage in build/resign/verify flows.
- **Risks:** `rimage_read_key()` does not check `PEM_read_PrivateKey()` success explicitly; legacy OpenSSL branches likely leak `RSA*` obtained via `EVP_PKEY_get1_RSA()`.
- **Study notes:** Reverses modulus/signature bytes to match manifest wire format.

### `sources/multimedia/sof/tools/rimage/src/plat_auth.c`
- **Purpose:** Fills platform-auth extension fields after final image sizing.
- **Important symbols/config:** `ri_adsp_meta_data_create_v1_8/v2_5`, `ri_plat_ext_data_create*`.
- **Dependencies:** Manifest offsets/structs and `image->image_end`.
- **Integration role:** Called before CSS/CSE/signing to finalize preload limits/sizes.
- **Risks:** Offset math is version-coupled and easy to regress with layout changes.
- **Study notes:** Also sets preload page count, which upstream signing and runtime loading depend on.

### `sources/multimedia/sof/tools/rimage/src/rimage.c`
- **Purpose:** CLI entrypoint and orchestration of parse/build/verify/resign/ext-man workflows.
- **Important symbols/config:** `main()`, option parsing (`-c/-o/-k/-s/-e/-y/-q/-l/-d/-Q`), `usage()`.
- **Dependencies:** `adsp_config`, module parser, manifest writers, ext manifest writer.
- **Integration role:** Top-level control plane that wires all subsystems through `struct image`.
- **Risks:** Global stdout redirection in quiet mode can hide diagnostics; strict requirement for key may constrain some use cases.
- **Study notes:** Uses parsed ADSP config to bind version-specific implementation via function pointers.

### `sources/multimedia/sof/tools/rimage/src/toml_utils.c`
- **Purpose:** Common TOML parsing helpers with typed conversion, context accounting, and error reporting.
- **Important symbols/config:** `parse_ctx_init()`, `assert_everything_parsed()`, `parse_uint*_key()`, `parse_printable_key()`, `parse_str_key()`, `parse_uuid()`, `parse_version()`.
- **Dependencies:** `toml` library and manifest/UUID types.
- **Integration role:** Core parser substrate used heavily by `adsp_config.c`.
- **Risks:** `parse_uuid()` uses `assert(parsed_uuid_fields == 11)` (fatal abort on malformed UUID in assert-enabled builds); hex parsers rely on `strtoul()` and errno, with limited lexical validation.
- **Study notes:** Strict unparsed-field detection is a key design trait and central to parser robustness.

