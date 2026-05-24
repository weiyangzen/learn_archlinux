# Research: sources/security/openssl/crypto/ffc/ffc_params_generate.c

Source group: `group-026874-1cd6805f0616`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ffc/build.info`
- Purpose: Defines the FFC compilation unit list and links it into both core `libcrypto` and provider-side `libfips.a`.
- Important symbols/configuration: `$COMMON` aggregates `ffc_params*`, key gen/validate, backend adapter, and DH named-group support; `SOURCE[...]=$COMMON` duplicates these objects into two library targets.
- Dependencies: OpenSSL build system metadata (`build.info` conventions), library paths `../../libcrypto` and `../../providers/libfips.a`.
- Integration role: Ensures the same FFC logic is available to legacy/libcrypto paths and FIPS/provider paths.
- Risks: Dual inclusion requires behavior parity across non-FIPS/FIPS compile guards; accidental divergence in conditional code can create runtime inconsistency.
- Study notes: Track `#ifdef FIPS_MODULE` and `#ifndef OPENSSL_NO_DH` branches in each source, since this file guarantees both targets consume them.

## `sources/security/openssl/crypto/ffc/ffc_backend.c`
- Purpose: Parses generic `OSSL_PARAM[]` input into `FFC_PARAMS`, shared by legacy EVP_PKEY backends and provider implementations.
- Important symbols/configuration: `ossl_ffc_params_fromdata`; parameter keys like `OSSL_PKEY_PARAM_GROUP_NAME`, `...FFC_P/Q/G`, `...GINDEX`, `...PCOUNTER`, `...COFACTOR`, `...SEED`, validation flags, digest and digest props.
- Dependencies: `internal/ffc.h`, `openssl/core_names.h`, BN allocation/conversion helpers, DH named group helpers in `ffc_dh.c`.
- Integration role: Bridge layer from provider-style typed params to internal FFC state used by generation/validation/key operations.
- Risks: Partial updates on parse failure rely on local BN cleanup correctness; type enforcement is strict (wrong param type hard-fails); group-name path unavailable in `OPENSSL_NO_DH` builds.
- Study notes: Ownership transfer happens at `set0_*` calls; digest fields store pointers (`mdname/mdprops`) rather than deep-copying here.

## `sources/security/openssl/crypto/ffc/ffc_dh.c`
- Purpose: Maintains DH named-group registry (FFDHE, MODP, RFC5114) and mapping utilities between name/uid/numbers and internal group records.
- Important symbols/configuration: `DH_NAMED_GROUP` table `dh_named_groups[]`; lookup APIs `ossl_ffc_name_to_dh_named_group`, `...uid_to...`, `...numbers_to...`; setters/getters including `ossl_ffc_named_group_set`.
- Dependencies: `internal/ffc.h`, `internal/nelem.h`, `crypto/bn_dh.h`, NID/SN constants, static BN constants for p/q/g.
- Integration role: Used by param import/export to normalize known groups and derive keylength/domain parameters quickly.
- Risks: `ossl_ffc_named_group_set` casts const BN pointers and installs them into mutable `FFC_PARAMS` fields; relies on static-data flags/lifetime discipline elsewhere.
- Study notes: FIPS and no-DH builds shrink available fields/groups; RFC5114 groups are excluded under `FIPS_MODULE`.

## `sources/security/openssl/crypto/ffc/ffc_key_generate.c`
- Purpose: Implements SP800-56Ar3 private key generation for FFC keys by candidate testing.
- Important symbols/configuration: `ossl_ffc_generate_private_key`; validates `N` against `2*s..qbits`; default `N` from `params->keylength` or `2*s`; samples with `BN_priv_rand_range_ex`.
- Dependencies: `internal/ffc.h`, BN context/arithmetic/random APIs.
- Integration role: Reusable private-key generation primitive for DH/DSA flows once valid domain parameters exist.
- Risks: Requires nonzero security strength `s`; requires `params->q`; malformed inputs return 0 without detailed reason codes.
- Study notes: Generated private key is in `[1, min(2^N-1, q-1)]` via sampling `< min(2^N, q)` then adding 1.

## `sources/security/openssl/crypto/ffc/ffc_key_validate.c`
- Purpose: Validates FFC public/private keys (partial and full public-key checks, private-key range checks).
- Important symbols/configuration: `ossl_ffc_validate_public_key_partial`, `ossl_ffc_validate_public_key`, `ossl_ffc_validate_private_key`; error flags like `FFC_ERROR_PUBKEY_TOO_SMALL`, `...TOO_LARGE`, `...INVALID`.
- Dependencies: `internal/ffc.h`, BN arithmetic/exponentiation, temporary `BN_CTX`.
- Integration role: Core key-assurance checks used by higher-level DH/DSA operations.
- Risks: Partial check is range-only; full check requires `q` for subgroup test (`pub^q mod p == 1`); caller must inspect `*ret` flags even when function returns success status.
- Study notes: API convention distinguishes operational failure (`return 0`) from validation outcome (`return 1` + bitflags in `*ret`).

## `sources/security/openssl/crypto/ffc/ffc_params.c`
- Purpose: Lifecycle, copy/compare, serialization (`to/from OSSL_PARAM` side is split across files), and printing support for `FFC_PARAMS`.
- Important symbols/configuration: init/cleanup/setters (`ossl_ffc_params_init`, `...cleanup`, `...set0_pqg`, `...set_seed`, flags toggles); copy logic `ossl_ffc_params_copy`; export builder `ossl_ffc_params_todata`; optional print `ossl_ffc_params_print`.
- Dependencies: `internal/ffc.h`, `internal/param_build_set.h`, `openssl/core_names.h`, BN APIs, optional ASN.1 BIO helpers outside FIPS.
- Integration role: Central state container utilities used by generation, validation, backend param translation, and diagnostics.
- Risks: `mdname/mdprops` are pointer assignments (no ownership copy); mixed static/dynamic BN ownership relies on `BN_FLG_STATIC_DATA` handling in `ffc_bn_cpy`; seed memory handling differs with pedantic zeroization mode.
- Study notes: Default flags enable `FFC_PARAM_FLAG_VALIDATE_PQG`; `pcounter` defaults `-1`; `gindex` defaults `FFC_UNVERIFIABLE_GINDEX`.

## `sources/security/openssl/crypto/ffc/ffc_params_generate.c`
- Purpose: Heavyweight FFC parameter generation/verification engine for FIPS 186-4 and legacy 186-2 paths, including p/q prime generation and generator g derivation/validation.
- Important symbols/configuration: `ossl_ffc_params_FIPS186_4_gen_verify` (main engine), `..._FIPS186_2_gen_verify`, wrappers `..._generate`; helpers `ffc_validate_LN`, `generate_q_*`, `generate_p`, `generate_canonical_g`, `generate_unverifiable_g`.
- Dependencies: EVP digest fetch/use, RAND, BN prime checks/modexp/montgomery, error libraries (`dherr`, `dsaerr`), compile-time `FIPS_MODULE` and algorithm-disable guards.
- Integration role: Canonical source of standards-driven domain parameter generation and reproducible validation; shared by both DH and DSA via `type`.
- Risks: Complex control flow with many mode/flag combinations (`GENERATE` vs `VERIFY`, PQ vs G checks); correctness depends on seed/counter/gindex presence and constraints; FIPS/non-FIPS rules differ materially.
- Study notes: Return status tri-state includes `UNVERIFIABLE_G`; canonical g requires seed + valid `gindex`, otherwise unverifiable generation path is used.

## `sources/security/openssl/crypto/ffc/ffc_params_validate.c`
- Purpose: Public validation entry points layering simple/full checks over generation-verification machinery.
- Important symbols/configuration: `ossl_ffc_params_validate_unverifiable_g`, `...FIPS186_4_validate`, `...FIPS186_2_validate`, `ossl_ffc_params_simple_validate`, `ossl_ffc_params_full_validate`.
- Dependencies: `internal/ffc.h`, BN prime checking, error raising (`DH_R_NOT_SUITABLE_GENERATOR`, `DSA_R_Q_NOT_PRIME`, `DSA_R_P_NOT_PRIME`), FIPS compile guards.
- Integration role: Chooses validation strictness based on available metadata (seed/counter) and build mode; provides a practical fallback when full provenance is absent.
- Risks: Without seed/counter, full historical verification is impossible; fallback path only does partial g plus primality checks, not full canonical regeneration proof.
- Study notes: Non-FIPS full-validate behavior branches on `params->seed`; legacy validation may be selected via `FFC_PARAM_FLAG_VALIDATE_LEGACY`.

