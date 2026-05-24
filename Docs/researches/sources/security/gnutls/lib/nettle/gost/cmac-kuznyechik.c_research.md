# Research: sources/security/gnutls/lib/nettle/gost/cmac-kuznyechik.c

Source group: `group-026665-84c3d6d3dfae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/nettle/gost/acpkm.c`
- **Purpose:** Implements ACPKM re-keying flow (R 1323565.1.017-2018) around a block cipher encrypt function.
- **Important symbols/config:** `acpkm_mesh_data` (fixed 32-byte constant), `acpkm_crypt`, `ctx->N` (rekey interval), `ctx->pos` (bytes consumed in current interval), `ACPKM_KEY_SIZE`.
- **Dependencies:** `nettle_cipher_func` and `nettle_set_key_func` callbacks; type/constant definitions from `acpkm.h`.
- **Integration role:** Generic wrapper used by higher-level GOST modes to periodically derive and install a new key from encrypting fixed mesh data.
- **Risks:** No explicit zeroization of `new_key`; correctness relies on caller choosing valid `N` and compatible cipher/key size; stateful `ctx->pos` means misuse across streams can desync rekey boundaries.
- **Study notes:** Rekey happens exactly at interval boundaries; tail bytes after final rekey are encrypted and `ctx->pos` is set to remaining tail length.

### `sources/security/gnutls/lib/nettle/gost/acpkm.h`
- **Purpose:** Public interface for ACPKM wrapper state and entrypoint.
- **Important symbols/config:** `struct acpkm_ctx { size_t N; size_t pos; }`, `ACPKM_CTX(type)` helper, `ACPKM_KEY_SIZE=32`, symbol remap `acpkm_crypt -> _gnutls_acpkm_crypt`.
- **Dependencies:** Nettle callback types from `nettle-types.h`.
- **Integration role:** Compile-time glue so GnuTLS can ship ACPKM even if upstream nettle API differs.
- **Risks:** `ACPKM_KEY_SIZE` is fixed at 32; unsuitable for ciphers with other key sizes unless wrapped carefully.

### `sources/security/gnutls/lib/nettle/gost/bignum-le.c`
- **Purpose:** Little-endian octet import/export helpers for `mpz_t`.
- **Important symbols/config:** `nettle_mpz_get_str_256_u_le`, `nettle_mpz_set_str_256_u_le`, `nettle_mpz_init_set_str_256_u_le`; uses `mpz_export/mpz_import` with order `-1` (least-significant word first).
- **Dependencies:** GMP (`mpz_*`), nettle bignum size helper, `assert`.
- **Integration role:** Normalizes LE integer encoding used by GOST key/signature material.
- **Risks:** Assertions enforce length constraints only in debug builds; caller must guarantee unsigned/non-negative semantics.
- **Study notes:** Export pads with zeros up to fixed `length`.

### `sources/security/gnutls/lib/nettle/gost/bignum-le.h`
- **Purpose:** Header for LE bignum helper APIs and symbol remapping.
- **Important symbols/config:** `_gnutls_*` name mangling macros; alias `nettle_mpz_sizeinbase_256_u_le`.
- **Dependencies:** Nettle meta/types + bignum headers.
- **Integration role:** Shared declaration point for GOST modules that serialize big integers.
- **Risks:** Comment says “big endian” for `*_u_le` API, which is documentation drift and can mislead audits.

### `sources/security/gnutls/lib/nettle/gost/cmac-kuznyechik.c`
- **Purpose:** CMAC wrappers for Kuznyechik when nettle lacks native support.
- **Important symbols/config:** `cmac_kuznyechik_set_key/update/digest`, compile guard `#ifndef HAVE_NETTLE_CMAC_KUZNYECHIK_UPDATE`, version split on `NETTLE_VERSION_MAJOR`.
- **Dependencies:** `<nettle/cmac.h>` macros (`CMAC128_*`), local `gost/cmac.h`, Kuznyechik encrypt/set_key.
- **Integration role:** Backport compatibility layer to keep CMAC API available across nettle versions.
- **Risks:** Behavior is macro-driven; subtle API/signature differences across nettle majors must stay aligned.

### `sources/security/gnutls/lib/nettle/gost/cmac-magma.c`
- **Purpose:** CMAC wrappers for Magma when native nettle API is absent.
- **Important symbols/config:** `CMAC64_*` macro-based implementation; `NETTLE_VERSION_MAJOR` conditional digest signature.
- **Dependencies:** `magma.h`, local `cmac.h`, `<nettle/cmac.h>`.
- **Integration role:** Provides GOST 64-bit block CMAC without hard dependency on newer nettle.
- **Risks:** Same compatibility sensitivity as Kuznyechik CMAC wrappers.

### `sources/security/gnutls/lib/nettle/gost/cmac.h`
- **Purpose:** Declares fallback CMAC contexts/APIs for Magma and Kuznyechik.
- **Important symbols/config:** `HAVE_NETTLE_CMAC_*` compile guards; `CMAC64_CTX(struct magma_ctx)` / `CMAC128_CTX(struct kuznyechik_ctx)`; `_gnutls_` symbol remaps.
- **Dependencies:** `magma.h`, `kuznyechik.h`, `<nettle/version.h>`.
- **Integration role:** Central compatibility contract for GOST CMAC across differing nettle capabilities.
- **Risks:** Dual guard blocks increase chance of partial-availability misconfiguration if build flags are inconsistent.

### `sources/security/gnutls/lib/nettle/gost/gost-wrap.c`
- **Purpose:** Implements CryptoPro key derivation + key wrap/unwrap for GOST28147 keys.
- **Important symbols/config:** `gost28147_kdf_cryptopro`, `gost28147_key_wrap_cryptopro`, `gost28147_key_unwrap_cryptopro`; uses UKM and 4-byte IMIT tag.
- **Dependencies:** `gost28147` cipher + IMIT MAC APIs, CFB mode (`cfb_encrypt`), constant-time compare `memeql_sec`.
- **Integration role:** Supplies interoperable key wrapping used in GOST PKI/transport profiles.
- **Risks:** `assert` on UKM size (runtime guard disappears in release); local derived key `kd` not explicitly cleared; correctness tightly coupled to endian helpers and parameter-set selection.
- **Study notes:** KDF iterates 8 rounds with UKM-controlled partitioned sums, then CFB-encrypts key material in place.

### `sources/security/gnutls/lib/nettle/gost/gost28147.c`
- **Purpose:** Full software implementation of GOST 28147-89 primitives and related modes/MAC, with many parameter sets.
- **Important symbols/config:** Large `gost28147_param_*` S-box tables, `GOST_ENCRYPT_ROUND` macro, `gost28147_encrypt/decrypt_simple`, stateful `key_meshing` and `key_count`, CNT mode API, IMIT MAC API.
- **Dependencies:** `gost28147.h`, `nettle-write.h`, endian macros, `memxor3`, `MD_UPDATE` macro, compile guard `#ifndef HAVE_NETTLE_GOST28147_SET_KEY`.
- **Integration role:** Core crypto engine for legacy GOST, plus shared primitive for Magma and key-wrap flows.
- **Risks:** Very table-heavy and hard to audit manually; multiple mode/state paths rely on `key_count==1024` meshing boundary; many `assert`-based input checks; no explicit key wiping; side-channel profile is table-lookup based.
- **Study notes:** IMIT digest truncates to 4 bytes and includes special handling for short/first-block cases; CNT mode keeps leftover keystream bytes in `ctx->buffer`.

### `sources/security/gnutls/lib/nettle/gost/gost28147.h`
- **Purpose:** Public declarations/constants for GOST28147 cipher, CNT mode, key wrap, and IMIT MAC.
- **Important symbols/config:** block/key sizes, `struct gost28147_ctx`, `struct gost28147_param`, exported param-set constants, `_gnutls_*` symbol remaps, version-conditional IMIT digest signature.
- **Dependencies:** Nettle types/version; local compile guard on missing nettle implementation.
- **Integration role:** Shared ABI surface for all local modules consuming GOST28147 primitives.
- **Risks:** API mixes stateless and stateful variants (`const` ctx vs mutable key-meshing flows), so caller must choose correctly.

### `sources/security/gnutls/lib/nettle/gost/gostdsa-mask.c`
- **Purpose:** Unmasks packed/masked GOST DSA private key representation.
- **Important symbols/config:** `gostdsa_unmask_key`, hardcoded subgroup orders `GOST_GC256B_Q` and `GOST_GC512A_Q`.
- **Dependencies:** ECC curve identity helpers (`nettle_get_gost_gc256b/gc512a`), GMP big-int ops.
- **Integration role:** Preprocessing step for key import paths using masked-key encoding.
- **Risks:** Calls `abort()` for unsupported curves (hard failure); no support for additional GOST curves without code change.
- **Study notes:** Logic slices key into `bits`-wide chunks and multiplies chained masks modulo curve order.

### `sources/security/gnutls/lib/nettle/gost/gostdsa2.h`
- **Purpose:** Declaration and symbol remap for GOST DSA key unmask helper.
- **Important symbols/config:** `gostdsa_unmask_key -> _gnutls_gostdsa_unmask_key`.
- **Dependencies:** `<nettle/ecc.h>`.
- **Integration role:** Minimal interface used by key parsing/validation code.
- **Risks:** Single-function surface; failures are mainly inherited from implementation (`abort` on unknown curve).

### `sources/security/gnutls/lib/nettle/gost/kuznyechik.c`
- **Purpose:** Software implementation of GOST R 34.12-2015 Kuznyechik block cipher.
- **Important symbols/config:** transforms `S/Sinv`, `LSX`, `XLiSi`, `Linv`, key schedule `subkey`, public `kuznyechik_set_key/encrypt/decrypt`; guarded by `#ifndef HAVE_NETTLE_KUZNYECHIK_SET_KEY`.
- **Dependencies:** `kuztable.h` lookup tables (`pi`, inverse tables, LS tables), `memxor/memxor3`.
- **Integration role:** Local fallback cipher backend for GOST suites and CMAC-kuznyechik.
- **Risks:** Table-driven implementation may leak via cache timing; temporary buffers not wiped; clang-analyzer workaround `assert(0)` branch indicates tooling fragility.
- **Study notes:** Precomputes 10 round keys and inverse-transformed decryption keys (`dekey`) for faster decrypt path.

### `sources/security/gnutls/lib/nettle/gost/kuznyechik.h`
- **Purpose:** Public declarations/constants for local Kuznyechik fallback.
- **Important symbols/config:** key/block sizes, `struct kuznyechik_ctx` with round and inverse keys, symbol remaps.
- **Dependencies:** nettle types; compile guard on native nettle availability.
- **Integration role:** Header contract for cipher and CMAC wrapper modules.
- **Risks:** Defines `kuznyechik_set_param` macro but no matching API in this file set (likely compatibility leftover).

### `sources/security/gnutls/lib/nettle/gost/magma.c`
- **Purpose:** GOST R 34.12-2015 Magma implementation via GOST28147 primitive with TC26 Z S-box.
- **Important symbols/config:** `magma_set_key/encrypt/decrypt`; endian swap on input/output words; uses `gost28147_param_TC26_Z.sbox`.
- **Dependencies:** local `magma.h`, `gost28147_encrypt_simple/decrypt_simple` (from local or system nettle).
- **Integration role:** Provides modern Magma API while reusing proven 28147 core round function.
- **Risks:** Endianness conversion is easy to misuse if caller assumes native 28147 layout; assertions for block alignment only in debug.
- **Study notes:** Key schedule is simple 8-word load; no extra mode state.

### `sources/security/gnutls/lib/nettle/gost/magma.h`
- **Purpose:** Header for Magma fallback API.
- **Important symbols/config:** `MAGMA_KEY_SIZE=32`, `MAGMA_BLOCK_SIZE=8`, `struct magma_ctx`, symbol remaps.
- **Dependencies:** nettle types, compile guard on native nettle support.
- **Integration role:** Shared contract for Magma cipher and CMAC-magma wrapper.
- **Risks:** `magma_set_param` macro exists without corresponding function in this module set (API drift risk).

### `sources/security/gnutls/lib/nettle/gost/nettle-write.h`
- **Purpose:** Declares internal word-to-byte serialization helpers.
- **Important symbols/config:** `_nettle_write_be32`, `_nettle_write_le32`, `_nettle_write_le64`; all remapped to `_gnutls_nettle_ecc_write_*`.
- **Dependencies:** `stddef.h`, `stdint.h`.
- **Integration role:** Shared utility interface used by GOST code (and likely ECC code paths) for deterministic endian output.
- **Risks:** Cross-domain symbol names (`ecc_write_*` in GOST folder) can confuse maintainers and linkage audits.

### `sources/security/gnutls/lib/nettle/gost/write-le32.c`
- **Purpose:** Implements little-endian serializer for `uint32_t` word arrays with partial-word tail handling.
- **Important symbols/config:** `_nettle_write_le32(length, dst, src)`; uses `LE_WRITE_UINT32`.
- **Dependencies:** `nettle-write.h`, nettle macros.
- **Integration role:** Utility routine consumed by MAC/signature serialization paths needing LE byte output.
- **Risks:** No parameter validation beyond caller discipline; relies on caller providing sufficient `dst` space.
- **Study notes:** Writes full 32-bit words first, then emits leftover bytes from next word LSB-first.

