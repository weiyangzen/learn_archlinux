# Research: sources/base-system/cryptsetup/lib/libcryptsetup_macros.h

Source group: `group-001246-3e6b7ecec985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/Makemodule.am`
- Purpose: Automake module defining how `libcryptsetup` and helper `libutils_io` are built, linked, installed, and versioned.
- Important symbols/configuration: `lib_LTLIBRARIES += libcryptsetup.la`, `include_HEADERS += lib/libcryptsetup.h`, linker version script `-Wl,--version-script=.../libcryptsetup.sym`, `-version-info @LIBCRYPTSETUP_VERSION_INFO@`, pkg-config install (`libcryptsetup.pc`).
- Dependencies: Build-time/link-time deps include UUID, device-mapper, crypto backend/libs, Argon2, json-c, blkid, dl, libintl, plus internal `libcrypto_backend.la` and `libutils_io.la`.
- Integration role: Central build manifest tying all lib sources (LUKS1/2, verity, integrity, bitlk, fvault2, keyslot, random, dm wrappers) into one ABI-managed shared library.
- Risks: Misconfigured `@...@` substitutions or missing libs break build; symbol script mismatch can silently alter exported ABI; changing source list can cause missing functionality across crypt types.
- Study notes: Map this file with `libcryptsetup.sym` and `libcryptsetup.pc.in` to understand ABI + consumer-facing packaging contract.

## `sources/base-system/cryptsetup/lib/bitops.h`
- Purpose: Portability header for endian conversion, byte-swap, and bitmap bit operations.
- Important symbols/configuration: Fallback `bswap_16/32/64`, host-endian conversion macros (`htobe*`, `be*toh`, etc.), typed wrappers (`cpu_to_le32`, `be64_to_cpu`), bitmap macros (`setbit`, `clrbit`, `isset`, `isclr`), OpenBSD compatibility remaps.
- Dependencies: libc/platform headers (`byteswap.h`, `endian.h`, `sys/endian.h`, `sys/param.h`), compile-time endianness macro `WORDS_BIGENDIAN`.
- Integration role: Shared low-level utility included via `internal.h`; likely used in on-disk metadata parsing/serialization.
- Risks: Macro-based ops can hide type/sign issues; evaluating expressions with side effects in macros can be dangerous; endian fallback correctness is critical for metadata integrity.
- Study notes: Track all `cpu_to_*` and `*_to_cpu` callsites when auditing on-disk format handling.

## `sources/base-system/cryptsetup/lib/crypt_plain.c`
- Purpose: Implements passphrase-to-key derivation for PLAIN mode (`crypt_plain_hash`).
- Important symbols/configuration: Internal `hash()` loop using `crypt_hash_*`; supports `hash[:hash_length]`; special `"plain"` mode copies passphrase directly; zero-padding via `pad_size`; max hash spec length `PLAIN_HASH_LEN_MAX`.
- Dependencies: `libcryptsetup.h`, `internal.h`, crypto hash backend (`crypt_hash_init/write/final/destroy`), secure copy helper `crypt_safe_memcpy`.
- Integration role: Used by plain dm-crypt setup path before activation (`PLAIN_activate` declared in `internal.h`).
- Risks: `"plain"` mode is weak by design; length parsing via `sscanf("%zd")` must remain bounded by earlier checks; passphrase length enforcement differs between hashed and plain modes.
- Study notes: Compare behavior with CLI defaults and docs to ensure users don’t unknowingly use weak plain passphrase handling.

## `sources/base-system/cryptsetup/lib/internal.h`
- Purpose: Internal umbrella header for lib internals: shared includes, constants, macros, and cross-module function declarations.
- Important symbols/configuration: logging macros (`log_dbg`, etc.), internal constants (`LOG_MAX_LEN`, `CRYPT_SUBDEV`, `CRYPT_LUKS2_HW_OPAL`), volume-key APIs, device backend APIs, keyring helpers, PBKDF/random helpers, lock helpers, overflow helper `uint64_mult_overflow`.
- Dependencies: Pulls most internal subsystems (`utils_*`, crypto backend, storage wrappers, keyring, dm, loop, blkid), plus public API header.
- Integration role: Primary internal contract surface binding many implementation files into one coherent library.
- Risks: High coupling; changes can ripple widely; internal/public boundary mistakes can leak implementation assumptions; inline helpers (overflow/memory) must stay correct across architectures.
- Study notes: Use this as the index for “where functionality lives” before diving into specific `.c` files.

## `sources/base-system/cryptsetup/lib/keyslot_context.c`
- Purpose: Implements keyslot-context abstraction and public init/free APIs for multiple credential sources (passphrase, keyfile, token, key, signed key, keyring, volume-key-in-keyring).
- Important symbols/configuration: `crypt_keyslot_context_init_by_*` (old/new symbol-versioned variants), dispatch function pointers (`get_luks2_key`, `get_passphrase`, etc.), self-contained mode (`KC_VERSION_SELF_CONTAINED`) memory ownership, per-context error capture `kc->error`.
- Dependencies: LUKS1/LUKS2, BITLK, FVAULT2 modules; keyring and keyfile read APIs; safe-memory helpers; symbol-version macros from `libcryptsetup_symver.h`.
- Integration role: Core polymorphic bridge used by modern keyslot/context-based APIs (`crypt_activate_by_keyslot_context`, `crypt_keyslot_add_by_keyslot_context`, resume/get-key flows).
- Risks: Sensitive-memory lifecycle complexity (must wipe/free correctly); mixed ownership between v1/v2 context semantics; token/keyring flows can fail with ambiguous user-facing errors if misused.
- Study notes: Follow init → use (function pointers) → destroy path per context type to verify no leaks and no dangling external pointers.

## `sources/base-system/cryptsetup/lib/keyslot_context.h`
- Purpose: Declares internal keyslot-context structure, function-pointer interfaces, and internal init/destroy helpers.
- Important symbols/configuration: `struct crypt_keyslot_context` union layouts for each type, callback typedefs for retrieving keys/passphrases, versions `KC_VERSION_BASIC` vs `KC_VERSION_SELF_CONTAINED`.
- Dependencies: `internal.h`, forward declarations for BitLocker/FileVault2 parameter structs.
- Integration role: Shared internal ABI between keyslot_context implementation and higher-level keyslot/activation logic.
- Risks: Struct/function-pointer contract drift can cause runtime misdispatch; union member misuse across `type` variants is error-prone.
- Study notes: Treat as the canonical model for credential-source polymorphism in libcryptsetup internals.

## `sources/base-system/cryptsetup/lib/libcryptsetup.h`
- Purpose: Public API header for libcryptsetup (device init/load/format/activate/keyslots/tokens/reencryption/wipe/keyring/etc.).
- Important symbols/configuration: public types (`crypt_device`, `crypt_keyslot_context`), device type constants (`CRYPT_LUKS1`, `CRYPT_LUKS2`, etc.), activation/keyslot/token/reencryption flags, context APIs, safe-memory APIs, token plugin ABI constants.
- Dependencies: Standard C types; implementation binds these APIs to internals and version-script exports.
- Integration role: Primary contract for external consumers (cryptsetup CLI and third-party programs).
- Risks: Extremely broad API surface; backward compatibility burden is high; some functions have subtle semantics (e.g., keyring/token/reencrypt multi-context behavior, deprecated compatibility variants).
- Study notes: Read alongside `libcryptsetup.sym` to see which declarations are actually exported by ABI version.

## `sources/base-system/cryptsetup/lib/libcryptsetup.pc.in`
- Purpose: Template for generated pkg-config metadata for consumers linking against libcryptsetup.
- Important symbols/configuration: `Version: @LIBCRYPTSETUP_VERSION@`, `Libs: -L${libdir} -lcryptsetup`, `Requires.private: @PKGMODULES@`, include path.
- Dependencies: Autoconf substitutions (`@prefix@`, `@PKGMODULES@`, etc.).
- Integration role: Build-system integration point for downstream packages.
- Risks: Wrong `Requires.private` or lib/include dirs cause downstream link failures or missing transitive deps.
- Study notes: Verify generated `.pc` against actual link requirements from `Makemodule.am`.

## `sources/base-system/cryptsetup/lib/libcryptsetup.sym`
- Purpose: GNU ld version-script controlling exported symbols and symbol version history.
- Important symbols/configuration: version blocks `CRYPTSETUP_2.0` through `CRYPTSETUP_2.9`; `local: *;` hides non-public symbols; repeated names across versions indicate ABI-evolved entries.
- Dependencies: Used by linker via `Makemodule.am` `--version-script`; coordinated with symbol-version wrappers in code.
- Integration role: Enforces ABI stability and compatibility across releases.
- Risks: Incorrect mapping can break runtime linking for older binaries; forgetting new exports leads to missing symbols despite header declarations.
- Study notes: Cross-check each newly introduced API in headers with corresponding version block entry.

## `sources/base-system/cryptsetup/lib/libcryptsetup_macros.h`
- Purpose: Shared constant and utility macros for internal code (casting, sizing, alignment, dm constants, defaults).
- Important symbols/configuration: `CONST_CAST`, `VOIDP_CAST`, `ARRAY_SIZE`, `MOVE_REF`, sector/alignment constants (`SECTOR_SHIFT`, `DEFAULT_DISK_ALIGNMENT`), dm UUID/name limits, OPAL PSID length, `LUKS_STRIPES`, `LUKS2_OBJECTS_MAX`.
- Dependencies: Standard C types and GNU extensions (statement-expression in `AT_LEAST`).
- Integration role: Central normalization of common constants and low-level helpers across modules.
- Risks: Macro semantics can hide side effects; GNU-extension macros may reduce portability to strict compilers/toolchains.
- Study notes: Audit any arithmetic/alignment-sensitive code that relies on these macros to prevent silent overflow/rounding bugs.

## `sources/base-system/cryptsetup/lib/libcryptsetup_symver.h`
- Purpose: Abstraction macros for defining old/new versioned public symbols with compiler/assembler support fallbacks.
- Important symbols/configuration: `_CRYPT_SYMVER`, `CRYPT_SYMBOL_EXPORT_OLD`, `CRYPT_SYMBOL_EXPORT_NEW`, fallback behavior when symbol versioning is unavailable.
- Dependencies: Compiler support (`__symver__` attribute or `.symver` asm), coordinated use with `libcryptsetup.sym`.
- Integration role: Enables side-by-side ABI-compatible function implementations when signatures/behavior change across versions.
- Risks: Misuse can produce wrong symbol aliasing or missing default symbol; fallback path changes behavior when toolchain lacks symbol-version support.
- Study notes: Compare macro-expanded names in object symbols when debugging ABI issues (`nm`, `readelf -Ws`).

