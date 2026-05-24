# Research: sources/base-system/libarchive/libarchive/archive_disk_acl_darwin.c

Source group: `group-003624-0660918305fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/CMakeLists.txt`
- **Purpose:** Defines how `libarchive` is compiled, linked, and installed (shared + static targets, sources, public headers, manpages, tests).
- **Important symbols/config:** `libarchive_SOURCES`, `include_HEADERS`, `libarchive_MANS`, `BUILD_SHARED_LIBS`, `ENABLE_INSTALL`, `ARCHIVE_BLAKE2`, `ARCHIVE_ACL_*`, Windows/MSVC CRT toggles.
- **Dependencies:** Links `${ADDITIONAL_LIBS}`; conditionally includes Android headers and platform-specific source files.
- **Integration role:** Central build manifest that controls feature-to-source inclusion (ACL backend files, BLAKE2 sources, Windows/POSIX variants).
- **Risks:** Feature macros must stay aligned with available source files and platform capabilities; mismatch can produce link/build failures.
- **Study notes:** Track conditional `LIST(APPEND ...)` blocks first; they explain most portability behavior.

## FILE: `sources/base-system/libarchive/libarchive/archive.h`
- **Purpose:** Public libarchive API contract: types, constants, callback signatures, read/write/disk/match APIs, feature/version reporting.
- **Important symbols/config:** `ARCHIVE_VERSION_NUMBER` (`3009000`), `__LA_DECL`, `ARCHIVE_*` status codes, filter/format IDs, extraction flags, deprecation guards `< 4000000`.
- **Dependencies:** Standard C/POSIX headers; platform/compiler conditionals for integer types and export attributes.
- **Integration role:** Stable boundary between libarchive internals and applications/tools using archive read/write/extract/traversal functionality.
- **Risks:** Large API surface with compatibility shims; mixing header/library versions can create subtle runtime behavior mismatches.
- **Study notes:** Focus on callback lifecycle (`open/read/skip/seek/close/free`) and stateful read/write workflow docs embedded in comments.

## FILE: `sources/base-system/libarchive/libarchive/archive_acl.c`
- **Purpose:** Internal ACL engine: store/copy/iterate ACL entries, parse text ACLs, and serialize ACLs (narrow/wide) for POSIX.1e and NFSv4 forms.
- **Important symbols/config:** `archive_acl_*` core functions, `acl_special`, `acl_new_entry`, `archive_acl_from_text_*`, `archive_acl_to_text_*`, NFSv4 perm/flag maps.
- **Dependencies:** `archive_acl_private.h`, `archive_entry.h`, `archive_private.h`, `archive_mstring` conversion helpers.
- **Integration role:** Canonical ACL normalization layer used by archive entry handling and platform ACL adapters.
- **Risks:** Complex parser paths (Solaris quirks, default ACL syntax, optional IDs) can downgrade to `ARCHIVE_WARN`; careful error-path handling needed.
- **Study notes:** Understand the split between mode-mapped entries (stored in `mode`) and extended entries (linked list); this drives reset/next/text output behavior.

## FILE: `sources/base-system/libarchive/libarchive/archive_acl_private.h`
- **Purpose:** Internal ACL data model and function declarations.
- **Important symbols/config:** `struct archive_acl_entry`, `struct archive_acl`, prototypes for add/reset/next/parse/render routines.
- **Dependencies:** Internal-only guard `__LIBARCHIVE_BUILD`; depends on `archive_string.h` (`archive_mstring`).
- **Integration role:** Shared private contract between ACL implementation and other internal modules.
- **Risks:** Direct struct layout coupling across internal units; field changes require coordinated updates.
- **Study notes:** `acl_state` and cached `acl_text`/`acl_text_w` are key to iteration and text caching semantics.

## FILE: `sources/base-system/libarchive/libarchive/archive_blake2.h`
- **Purpose:** Public/internal reference BLAKE2 API declarations and state/parameter struct definitions.
- **Important symbols/config:** constants (`BLAKE2S_*`, `BLAKE2B_*`), packed param structs, streaming/simple API prototypes, compile-time size assertions.
- **Dependencies:** `<stdint.h>`, `<stddef.h>`, compiler-specific `BLAKE2_PACKED`.
- **Integration role:** Header contract for bundled BLAKE2 reference implementations used when enabled by build config.
- **Risks:** Struct packing and endian assumptions are sensitive; ABI/layout mismatches would break digest correctness.
- **Study notes:** Distinguish `blake2s/b`, parallel `sp/bp`, and variable-length `xs/xb` API families.

## FILE: `sources/base-system/libarchive/libarchive/archive_blake2_impl.h`
- **Purpose:** Low-level helpers for BLAKE2 implementations (load/store endian helpers, rotates, secure zeroing).
- **Important symbols/config:** `load16/32/48/64`, `store16/32/48/64`, `rotr32/64`, `secure_zero_memory`, `BLAKE2_INLINE`.
- **Dependencies:** `NATIVE_LITTLE_ENDIAN` macro, `__LA_LIBC_CC` calling-convention macro from platform headers.
- **Integration role:** Shared primitive layer for `archive_blake2*_ref.c` implementations.
- **Risks:** Endian/bit-ops bugs directly corrupt hash outputs; zeroization relies on volatile function pointer trick.
- **Study notes:** Verify how `NATIVE_LITTLE_ENDIAN` is defined in platform config when debugging cross-arch issues.

## FILE: `sources/base-system/libarchive/libarchive/archive_blake2s_ref.c`
- **Purpose:** Reference implementation of BLAKE2s (init/update/final/simple API).
- **Important symbols/config:** `blake2s_IV`, `blake2s_sigma`, `G`/`ROUND` macros, keyed init path with stack key block wipe.
- **Dependencies:** `archive_blake2.h` + `archive_blake2_impl.h`; optional self-test blocks.
- **Integration role:** Provides concrete BLAKE2s functionality when compiled into libarchive.
- **Risks:** Macro-heavy compression logic is hard to audit; repeated finalization rejected via last-block guard.
- **Study notes:** Counter handling (`t[]`) and final block flags (`f[]`) are critical for correctness.

## FILE: `sources/base-system/libarchive/libarchive/archive_blake2sp_ref.c`
- **Purpose:** Reference implementation of parallel BLAKE2sp (8-way BLAKE2s tree mode).
- **Important symbols/config:** `PARALLELISM_DEGREE 8`, leaf/root init params, optional `_OPENMP` parallel loops.
- **Dependencies:** `archive_blake2.h`, `archive_blake2_impl.h`, optionally `<omp.h>`.
- **Integration role:** Optional higher-throughput BLAKE2 variant for environments enabling this source.
- **Risks:** Parallel update/final paths are more complex; thread scheduling differences can complicate debugging/perf validation.
- **Study notes:** Data striping pattern (`i * BLAKE2S_BLOCKBYTES`) and root aggregation explain output determinism.

## FILE: `sources/base-system/libarchive/libarchive/archive_check_magic.c`
- **Purpose:** Internal API misuse guard: validates handle magic + state transitions.
- **Important symbols/config:** `__archive_check_magic`, `ARCHIVE_*_MAGIC`, `ARCHIVE_STATE_*`, emergency `diediedie()`.
- **Dependencies:** `archive_private.h`, platform `write(2)`/`abort`, Windows debug break support.
- **Integration role:** Defensive runtime checks across libarchive entry points to catch programmer errors early.
- **Risks:** Invalid handle types can hard-abort; state violations force `ARCHIVE_STATE_FATAL`.
- **Study notes:** Distinguish fatal abort path (bad handle type) vs recoverable `ARCHIVE_FATAL` return (wrong magic/state).

## FILE: `sources/base-system/libarchive/libarchive/archive_cmdline.c`
- **Purpose:** Parses command-line strings into argv arrays for internal program/filter execution.
- **Important symbols/config:** `__archive_cmdline_parse`, `extract_quotation`, `get_argument`, `cmdline_add_arg`.
- **Dependencies:** `archive_cmdline_private.h`, `archive_string.h`, libc allocation/string APIs.
- **Integration role:** Utility layer for features that invoke external helper programs with parsed args.
- **Risks:** Minimal shell parsing model (spaces, quotes, backslash) is intentionally limited; malformed quotes return `ARCHIVE_FAILED`.
- **Study notes:** First parsed token becomes `path`; argv[0] is basename (`strrchr('/', ...)` behavior).

## FILE: `sources/base-system/libarchive/libarchive/archive_cmdline_private.h`
- **Purpose:** Internal struct/API declarations for command-line parsing helper.
- **Important symbols/config:** `struct archive_cmdline { path, argv, argc }`, allocate/parse/free prototypes.
- **Dependencies:** Build guards permit internal and test builds (`__LIBARCHIVE_BUILD` / `__LIBARCHIVE_TEST`).
- **Integration role:** Shared private header for cmdline utility and its consumers/tests.
- **Risks:** Manual memory ownership across `path` and `argv` entries; callers must use free API.
- **Study notes:** Simple shape makes it easy to fuzz parse/free lifecycle.

## FILE: `sources/base-system/libarchive/libarchive/archive_crc32.h`
- **Purpose:** Internal fallback CRC32 implementation when zlib is unavailable.
- **Important symbols/config:** static `crc32(...)` drop-in signature, lazy static table init, 8-byte unrolled loop.
- **Dependencies:** none beyond `<stddef.h>`; internal-use guard only.
- **Integration role:** Maintains ZIP validation capability without zlib linkage.
- **Risks:** Static non-locked table init may race in multithreaded first use; “good enough” for portability but not strongest concurrency design.
- **Study notes:** Returns zlib-compatible polynomial/result framing (`^ 0xffffffffUL` pre/post).

## FILE: `sources/base-system/libarchive/libarchive/archive_cryptor.c`
- **Purpose:** Pluggable crypto backend implementation for PBKDF2-SHA1 and AES-CTR encrypt/decrypt helpers.
- **Important symbols/config:** backend-specific `pbkdf2_sha1`, `aes_ctr_*`, `ARCHIVE_CRYPTOR_STUB`, exported `__archive_cryptor` function table.
- **Dependencies:** Selected via compile-time macros for CommonCrypto, Windows CNG, mbedTLS, Nettle, OpenSSL, or stub.
- **Integration role:** Single abstraction point used by archive formats requiring password derivation and CTR stream transforms.
- **Risks:** Backend discrepancies and key/nonce cleanup behavior differ; stub mode returns `CRYPTOR_STUB_FUNCTION` and must be handled by callers.
- **Study notes:** AES-CTR counter increments little-endian over first 8 nonce bytes; both encrypt/decrypt use same CTR core.

## FILE: `sources/base-system/libarchive/libarchive/archive_cryptor_private.h`
- **Purpose:** Internal crypto abstraction types, backend context structs, and macro wrappers.
- **Important symbols/config:** `archive_crypto_ctx` per backend, `AES_BLOCK_SIZE`, `AES_MAX_KEY_SIZE`, `struct archive_cryptor`, `CRYPTOR_STUB_FUNCTION`.
- **Dependencies:** platform crypto headers chosen by feature probes/macros.
- **Integration role:** Compile-time switchboard that normalizes heterogeneous crypto APIs into one internal interface.
- **Risks:** Backend macro misconfiguration can silently drop to stub or break type expectations.
- **Study notes:** Wrapper macros (`archive_pbkdf2_sha1`, `archive_*aes_ctr_*`) are the intended call surface for internal code.

## FILE: `sources/base-system/libarchive/libarchive/archive_digest.c`
- **Purpose:** Implements digest adapter functions (MD5, RIPEMD160, SHA1/256/384/512) across many crypto providers.
- **Important symbols/config:** per-algorithm `__archive_*init/update/final` variants, Windows BCrypt helper trio, exported `__archive_digest`.
- **Dependencies:** `archive_digest_private.h` macros/types; provider libraries selected at compile time.
- **Integration role:** Central digest dispatch used by format readers/writers for checksums/signature-like metadata handling.
- **Risks:** Many conditional branches increase maintenance load; provider API differences can cause subtle behavior mismatches.
- **Study notes:** Provider priority is documented at file end; OpenSSL path includes workaround for “empty context finalization” cases.

## FILE: `sources/base-system/libarchive/libarchive/archive_digest_private.h`
- **Purpose:** Internal digest backend detection, includes, context typedefs, capability macros, and function-table interface.
- **Important symbols/config:** `ARCHIVE_CRYPTO_*` feature matrix, `archive_*_ctx` typedef selection, `ARCHIVE_HAS_*`, macro wrappers to `__archive_digest`.
- **Dependencies:** Requires config header first; conditionally includes libc/libmd/CommonCrypto/mbedTLS/Nettle/OpenSSL/BCrypt headers.
- **Integration role:** Header-level compatibility layer that allows `archive_digest.c` and callers to remain backend-agnostic.
- **Risks:** Incorrect probe macros lead to wrong typedef/include combinations and compile/runtime failures.
- **Study notes:** Read typedef blocks per hash algorithm to understand exactly which provider is active on a target platform.

## FILE: `sources/base-system/libarchive/libarchive/archive_disk_acl_darwin.c`
- **Purpose:** Darwin-specific ACL translation between macOS ACL APIs and libarchive’s internal ACL representation.
- **Important symbols/config:** `translate_acl`, `set_acl`, `translate_guid`, `add_trivial_nfs4_acl`, permission/flag mapping tables.
- **Dependencies:** Compiled only with `ARCHIVE_ACL_DARWIN`; uses `<sys/acl.h>`, membership UUID/UID/GID conversion APIs, read/write disk private APIs.
- **Integration role:** Platform bridge for reading ACLs from filesystem into entries and writing entry ACLs back to disk on macOS.
- **Risks:** macOS ACL model mismatch (no direct owner@/group@/everyone@) requires synthetic trivial NFSv4 ACL injection; portability edge cases likely.
- **Study notes:** Pay attention to fallback behavior on `EOPNOTSUPP` (treated as non-fatal filesystem capability gap).

