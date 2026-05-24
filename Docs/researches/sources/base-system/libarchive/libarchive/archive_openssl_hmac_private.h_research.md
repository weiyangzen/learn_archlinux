# Research: sources/base-system/libarchive/libarchive/archive_openssl_hmac_private.h

Source group: `group-003626-e046b518155c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_hmac.c`
- **Purpose:** Cross-platform HMAC-SHA1 backend implementation behind one internal vtable (`__archive_hmac`).
- **Important symbols/config:** `__libarchive_hmac_build_hack()`, backend-specific `__hmac_sha1_init/update/final/cleanup`, compile-time selection via `ARCHIVE_HMAC_USE_Apple_CommonCrypto`, `_WIN32 + Bcrypt`, `HAVE_LIBMBEDCRYPTO`, `HAVE_LIBNETTLE`, `HAVE_LIBCRYPTO`.
- **Dependencies:** CommonCrypto, Windows CNG (`bcrypt`), mbedTLS, nettle, OpenSSL APIs, plus `archive_hmac_private.h`.
- **Integration role:** Supplies a uniform SHA1-HMAC interface to other libarchive internals regardless of crypto provider.
- **Risks:** Backend behavior differences (output-length handling, error propagation, cleanup semantics) can diverge; OpenSSL 3 path does not visibly check `EVP_MAC_init` return; stub build compiles but always fails init.
- **Study notes:** Verify all call sites handle `init == -1` and do not assume SHA1 availability.

## `sources/base-system/libarchive/libarchive/archive_hmac_private.h`
- **Purpose:** Internal HMAC abstraction header and provider-dependent `archive_hmac_sha1_ctx` type mapping.
- **Important symbols/config:** `archive_hmac_sha1_ctx` typedef switches, `struct archive_hmac`, macro wrappers `archive_hmac_sha1_*`, `ARCHIVE_HMAC_USE_Apple_CommonCrypto`.
- **Dependencies:** Platform/feature macros and crypto headers (CommonCrypto, bcrypt, mbedtls, nettle, OpenSSL).
- **Integration role:** Defines the ABI contract implemented by `archive_hmac.c` and consumed internally.
- **Risks:** Preprocessor-driven type differences can cause subtle compile/link issues if config macros drift.
- **Study notes:** This is a key “single façade” layer for crypto portability.

## `sources/base-system/libarchive/libarchive/archive_match.c`
- **Purpose:** Implements archive entry filtering by pathname patterns, timestamps, and owner identity.
- **Important symbols/config:** `struct archive_match`, `PATTERN_IS_SET/TIME_IS_SET/ID_IS_SET`, inclusion recursion toggle, `archive_match_*` public APIs, red-black tree for per-path time rules.
- **Dependencies:** `archive_entry`, `archive_pathmatch`, `archive_rb`, `archive_mstring`, `archive_parse_date`, platform stat/find APIs.
- **Integration role:** Used by read/extract flows to decide whether entries are excluded before processing.
- **Risks:** Complex precedence (include vs exclude vs recursion) and cross-platform narrow/wide path handling are error-prone; many branches convert between WCS/MBS; unmatched inclusion bookkeeping can be fragile.
- **Study notes:** Prioritize tests around `path_excluded()`, time-flag validation, and `add_pattern_from_file()` block-splitting logic.

## `sources/base-system/libarchive/libarchive/archive_openssl_evp_private.h`
- **Purpose:** Compatibility shim for older OpenSSL/LibreSSL lacking `EVP_MD_CTX_new/free`.
- **Important symbols/config:** Inline `EVP_MD_CTX_new`, `EVP_MD_CTX_free`, version guards on `OPENSSL_VERSION_NUMBER` and `LIBRESSL_VERSION_NUMBER`.
- **Dependencies:** OpenSSL EVP headers plus libc `calloc/free/memset`.
- **Integration role:** Keeps hash/digest call sites version-agnostic.
- **Risks:** Cleanup depends on `EVP_MD_CTX_cleanup` semantics in legacy lib versions.
- **Study notes:** Typical “polyfill” pattern reused elsewhere in libarchive.

## `sources/base-system/libarchive/libarchive/archive_openssl_hmac_private.h`
- **Purpose:** Compatibility shim for legacy OpenSSL/LibreSSL HMAC context allocation APIs.
- **Important symbols/config:** Inline `HMAC_CTX_new/free` wrappers for old versions.
- **Dependencies:** `<openssl/hmac.h>`, version checks, libc allocation/zeroing.
- **Integration role:** Normalizes HMAC context lifecycle for internal code.
- **Risks:** Legacy cleanup correctness depends on old OpenSSL behavior.
- **Study notes:** Pairs directly with OpenSSL branch in `archive_hmac.c`.

## `sources/base-system/libarchive/libarchive/archive_options.c`
- **Purpose:** Central parser/dispatcher for module option strings like `module:opt=value` lists.
- **Important symbols/config:** `_archive_set_option`, `_archive_set_options`, `_archive_set_either_option`, `parse_option()`, special option `__ignore_wrong_module_name__`.
- **Dependencies:** `archive_options_private.h`, magic/state checks, callback `option_handler`.
- **Integration role:** Shared utility used by format/filter option APIs.
- **Risks:** In-place mutation of duplicated option string; return-code contract relies on sentinel values (`ARCHIVE_WARN - 1`) that handlers must honor.
- **Study notes:** Option grammar supports `!opt` (boolean off) and comma-separated batches.

## `sources/base-system/libarchive/libarchive/archive_options_private.h`
- **Purpose:** Internal declarations for option handling helpers and handler callback type.
- **Important symbols/config:** `typedef option_handler`, prototypes for `_archive_set_option(s)` and `_archive_set_either_option`.
- **Dependencies:** `archive_platform.h`, `archive_private.h`.
- **Integration role:** Small internal interface boundary for option plumbing.
- **Risks:** Misaligned handler return semantics propagate confusing errors.
- **Study notes:** Keep this synced with any new handler status conventions.

## `sources/base-system/libarchive/libarchive/archive_pack_dev.c`
- **Purpose:** Packs major/minor device numbers using multiple historical OS encodings.
- **Important symbols/config:** `pack_native`, format-specific packers (`pack_8_8`, `pack_12_20`, etc.), `formats[]` table + `pack_find()`.
- **Dependencies:** `archive_pack_dev.h`, system `major/minor/makedev` variants, `bsearch`.
- **Integration role:** Supports parsing/restoring device metadata from archives across platform conventions.
- **Risks:** Silent truncation/invalid ranges depend on encoding width; correctness depends on sorted `formats[]` and matching compare logic.
- **Study notes:** Error strings (`invalid major/minor`, `too many fields`) are part of caller diagnostics.

## `sources/base-system/libarchive/libarchive/archive_pack_dev.h`
- **Purpose:** Declares device-pack API and NetBSD encoding macros.
- **Important symbols/config:** `pack_t`, `pack_find`, `pack_native`, `major_netbsd/minor_netbsd/makedev_netbsd`.
- **Dependencies:** `dev_t`, integer types.
- **Integration role:** Header contract for device-number packing utilities.
- **Risks:** Macro math assumes bit layout widths; portability depends on type sizes.
- **Study notes:** Used where textual device tuples are converted to `dev_t`.

## `sources/base-system/libarchive/libarchive/archive_parse_date.c`
- **Purpose:** Natural-language date/time parser (`archive_parse_date`) using tokenization + recursive-descent phrase parsing.
- **Important symbols/config:** `gdstate`, `TimeWords[]` lexicon, phrase handlers (`timephrase`, `datephrase`, `relunitphrase`, etc.), `parse_unix_epoch('@...')`.
- **Dependencies:** libc time APIs (`localtime/gmtime` variants), platform macros, `archive.h`.
- **Integration role:** Feeds date-based filters (notably `archive_match_include_date*`).
- **Risks:** Ambiguous date forms resolved heuristically; token array fixed at 256; `consume_unsigned_number` overflow guard looks suspicious and should be verified.
- **Study notes:** Good target for fuzz/property tests around ambiguous/edge inputs and timezone/DST transitions.

## `sources/base-system/libarchive/libarchive/archive_pathmatch.c`
- **Purpose:** Glob-like path matcher with anchoring flags and wide-char variant.
- **Important symbols/config:** `__archive_pathmatch`, `__archive_pathmatch_w`, recursive matcher `pm/pm_w`, `MAX_RECURSION`, char-class handling (`pm_list`).
- **Dependencies:** `archive_pathmatch.h`, string/wchar utilities.
- **Integration role:** Core matcher used by archive inclusion/exclusion logic.
- **Risks:** Recursive wildcard matching can be expensive; recursion limit returns `-1` (error-like) and must be handled by callers.
- **Study notes:** Anchoring semantics (`^`, `$`, `PATHMATCH_NO_ANCHOR_*`) are intentionally non-shell-standard in places.

## `sources/base-system/libarchive/libarchive/archive_pathmatch.h`
- **Purpose:** Internal API/flags for pathname matching.
- **Important symbols/config:** `PATHMATCH_NO_ANCHOR_START`, `PATHMATCH_NO_ANCHOR_END`, exported `__archive_pathmatch*` and macros.
- **Dependencies:** wchar type availability from platform headers.
- **Integration role:** Shared contract for all pathname filtering components.
- **Risks:** Misuse of flags changes semantics significantly.
- **Study notes:** Header documents that `^/$` are only special when corresponding flags are set.

## `sources/base-system/libarchive/libarchive/archive_platform.h`
- **Purpose:** Central internal portability header and feature normalization layer.
- **Important symbols/config:** config include strategy (`PLATFORM_CONFIG_H`/`config.h`), Windows/Cygwin adaptations, fallback integer/macros, `ARCHIVE_ERRNO_*`, `__LA_LIBC_CC`, `__LA_FALLTHROUGH`.
- **Dependencies:** Generated config macros and many system headers.
- **Integration role:** First include for libarchive source; reduces per-file platform `#if` complexity.
- **Risks:** Any macro misconfiguration can cascade project-wide.
- **Study notes:** This file effectively defines build portability policy.

## `sources/base-system/libarchive/libarchive/archive_platform_acl.h`
- **Purpose:** Derives ACL capability macros from platform-specific config macros.
- **Important symbols/config:** `ARCHIVE_ACL_POSIX1E`, `ARCHIVE_ACL_NFS4`, `ARCHIVE_ACL_SUPPORT`.
- **Dependencies:** Predefined `ARCHIVE_ACL_*` config flags.
- **Integration role:** Feature gating for ACL read/write code paths.
- **Risks:** Incorrect compile-time capability detection leads to missing or broken ACL handling.
- **Study notes:** Pure macro layer; no runtime logic.

## `sources/base-system/libarchive/libarchive/archive_platform_stat.h`
- **Purpose:** Abstracts seek/stat types and wrappers across Windows vs POSIX.
- **Important symbols/config:** `la_seek_t`, `la_seek_stat_t`, `la_seek_fstat`, `la_seek_stat`.
- **Dependencies:** Windows-specific `__la_seek_*` implementations or POSIX `stat/fstat`.
- **Integration role:** Normalizes metadata access for code that depends on seek/stat sizes.
- **Risks:** Struct layout mismatch on Windows can break metadata interpretation.
- **Study notes:** Newer SPDX header indicates recent maintenance touch.

## `sources/base-system/libarchive/libarchive/archive_platform_xattr.h`
- **Purpose:** Determines whether extended-attribute support is compiled in.
- **Important symbols/config:** `ARCHIVE_XATTR_SUPPORT` derived from platform xattr macros.
- **Dependencies:** `ARCHIVE_XATTR_*` config flags.
- **Integration role:** Compile-time feature gate for xattr functionality.
- **Risks:** Capability misdetection causes missing features or dead code.
- **Study notes:** Macro-only support layer similar to ACL header.

## `sources/base-system/libarchive/libarchive/archive_ppmd7.c`
- **Purpose:** Full PPMd7 codec engine (model, memory allocator, range decode/encode) imported from 7z codebase.
- **Important symbols/config:** `CPpmd7`, context/state macros, model update functions (`UpdateModel`, `Rescale`, `CreateSuccessors`), range coder vtables, exported `__archive_ppmd7_functions`.
- **Dependencies:** `archive_ppmd7_private.h`, common PPMd types, allocator/time-neutral C runtime.
- **Integration role:** Compression/decompression backend used by archive formats that embed PPMd7.
- **Risks:** High algorithmic complexity and pointer/offset dual-mode (`PPMD_32BIT`) make memory corruption bugs plausible; restoration paths on allocation failure restart model abruptly.
- **Study notes:** Treat as third-party algorithm core; prioritize regression/fuzz tests over refactoring.

## `sources/base-system/libarchive/libarchive/archive_ppmd7_private.h`
- **Purpose:** Internal type/API definitions for PPMd7 codec.
- **Important symbols/config:** `CPpmd7_Context`, `CPpmd7`, range decoder/encoder structs, `IPpmd7` function table, order/memory limits.
- **Dependencies:** `archive_ppmd_private.h`.
- **Integration role:** Interface consumed by PPMd7 callers and implemented by `archive_ppmd7.c`.
- **Risks:** Many layout-sensitive fields and macros; ABI breakage likely if reordered.
- **Study notes:** Vtable export pattern mirrors other codec integrations.

## `sources/base-system/libarchive/libarchive/archive_ppmd8.c`
- **Purpose:** PPMd8 decoder/model implementation (plus model maintenance and memory restoration logic).
- **Important symbols/config:** `CPpmd8` operations (`Ppmd8_Construct/Alloc/Init`, `UpdateModel`, `RestoreModel`, `Ppmd8_DecodeSymbol`), exported `__archive_ppmd8_functions`.
- **Dependencies:** `archive_ppmd8_private.h`, shared PPMd primitives.
- **Integration role:** Backend for formats using PPMd variant I.
- **Risks:** Complex restore strategies (`RESTART`, `CUT_OFF`, optional freeze) and custom allocator can fail subtly under memory pressure.
- **Study notes:** Comments mention fixed bug vs original upstream behavior; compatibility nuances matter for old archives.

## `sources/base-system/libarchive/libarchive/archive_ppmd8_private.h`
- **Purpose:** Internal PPMd8 structures, constants, macros, and API vtable declaration.
- **Important symbols/config:** `PPMD8_MIN/MAX_ORDER`, packed `CPpmd8_Context`, restore method enum, `Ppmd8_GetBinSumm` macro, `IPpmd8`.
- **Dependencies:** `archive_ppmd_private.h`.
- **Integration role:** Header contract binding PPMd8 implementation to callers.
- **Risks:** `#pragma pack` and pointer/offset dual representation are portability-sensitive.
- **Study notes:** FREEZE mode support is intentionally disabled by default due to compatibility concerns.

## `sources/base-system/libarchive/libarchive/archive_ppmd_private.h`
- **Purpose:** Shared low-level PPMd types/macros and byte I/O interfaces.
- **Important symbols/config:** integer typedefs (`Byte`, `UInt32`, etc.), `IByteIn/IByteOut`, `CPpmd_State`, probability update macros, `PPMD_32BIT` selection.
- **Dependencies:** `archive_read_private.h` (and write type via forward use), platform integer configuration.
- **Integration role:** Common foundation for both PPMd7 and PPMd8 implementations.
- **Risks:** Type-width assumptions heavily affect codec correctness.
- **Study notes:** This is the canonical place to understand shared PPMd data representation.

## `sources/base-system/libarchive/libarchive/archive_private.h`
- **Purpose:** Core internal libarchive definitions: `struct archive`, magic/state model, vtable, utility declarations.
- **Important symbols/config:** `ARCHIVE_*_MAGIC`, `ARCHIVE_STATE_*`, `archive_check_magic` macro, `struct archive_vtable`, error/state fields in `struct archive`.
- **Dependencies:** `archive.h`, `archive_string.h`, optional `iconv.h`.
- **Integration role:** Central internal ABI used by read/write/match subsystems.
- **Risks:** State-machine misuse can cause subtle API contract breaks; many files depend on exact struct layout and semantics.
- **Study notes:** Any change here has repo-wide impact.

## `sources/base-system/libarchive/libarchive/archive_random.c`
- **Purpose:** Internal random-bytes provider with platform-specific backends.
- **Important symbols/config:** `archive_random()`, Windows BCrypt RNG path, fallback `la_arc4random_buf` (OpenBSD-derived RC4-based generator) when `arc4random_buf` unavailable.
- **Dependencies:** bcrypt on Windows; `/dev/urandom`, pthread, timeval/process APIs for fallback.
- **Integration role:** Supplies randomness for features needing non-deterministic bytes.
- **Risks:** RC4 fallback is legacy and weaker than modern CSPRNG designs; entropy acquisition failure path falls back to low-entropy process/time data.
- **Study notes:** Prefer system `arc4random_buf`/OS RNG where available; fallback should be reviewed for current security expectations.

## `sources/base-system/libarchive/libarchive/archive_random_private.h`
- **Purpose:** Internal declaration for random-byte API.
- **Important symbols/config:** `int archive_random(void *buf, size_t nbytes);`
- **Dependencies:** Internal build guard only.
- **Integration role:** Minimal header surface for callers of random utility.
- **Risks:** None beyond underlying implementation risks.
- **Study notes:** Simple boundary header.

## `sources/base-system/libarchive/libarchive/archive_rb.c`
- **Purpose:** Internal red-black tree implementation (NetBSD-derived) with insert/find/remove/iterate and rebalancing.
- **Important symbols/config:** `__archive_rb_tree_*` APIs, rotation/rebalance helpers, bit-packed parent/color/position metadata in `rb_info`.
- **Dependencies:** `archive_rb.h`, low-level pointer/bit operations.
- **Integration role:** Generic ordered container used by match/time-exclusion and potentially other internal indices.
- **Risks:** Complex removal/rebalance code is correctness-critical; tree can silently corrupt if compare callbacks violate ordering contract.
- **Study notes:** Review alongside `archive_rb.h` comments about compare function sign conventions.

## `sources/base-system/libarchive/libarchive/archive_rb.h`
- **Purpose:** Public-to-internal header for RB-tree node/tree structs, callback contracts, and traversal macros.
- **Important symbols/config:** `struct archive_rb_node`, `struct archive_rb_tree_ops`, insertion/find/remove/iterate prototypes, foreach macros.
- **Dependencies:** `uintptr_t` and callback implementations.
- **Integration role:** Shared reusable tree interface for internal modules.
- **Risks:** Non-intuitive compare semantics (“positive means node < key”) are easy to misuse.
- **Study notes:** Keep compare callback behavior consistent with implementation expectations.

## `sources/base-system/libarchive/libarchive/archive_read.3`
- **Purpose:** Man page describing libarchive streaming read API lifecycle.
- **Important symbols/config:** Workflow sections (`archive_read_new`, support filters/formats, set options, open, iterate/read/extract, close/free), example callbacks.
- **Dependencies:** Other manpages and API symbols in `archive.h`.
- **Integration role:** User-facing documentation entry point for archive reading.
- **Risks:** Dated docs can diverge from implementation details/options over time.
- **Study notes:** Useful high-level map for tracing call flow in code (`read_new` -> `support_*` -> `open` -> `next_header`/`data` -> `free`).

