# Chunk Research Report

- Source: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Chunk id: `chunk-05a1e67bf543-00004-of-00005`
- Byte range: `786432-1048576` (`0x000C0000-0x000FFFFF`)
- Chunk length: `262144` bytes (`256 KiB`)
- Analysis scope: this report only covers evidence visible in this byte range.

## Overview

This chunk is a **data-heavy region** of a signed EFI binary, dominated by:
- OpenSSL object/algorithm name tables (OID short names, long names, and related labels).
- Embedded source file path strings and assertion/error strings that indicate linked OpenSSL components.
- Large relocation/pointer-like numeric tables near the latter half of the chunk.

No direct high-level application logic for shim entry sequencing is plainly visible in this slice, but this range materially documents cryptographic capability metadata and memory/object plumbing used by linked crypto/ASN.1/X.509 routines.

## Visible APIs / Interfaces / Data

## 1) Algorithm and OID naming tables

Early bytes contain dense null-terminated identifiers and display names commonly associated with OpenSSL object databases. Examples in-range:
- `camellia-192-ofb`, `CAMELLIA-256-OFB`, `camellia-256-ofb`
- `SEED-ECB`, `seed-cbc`, `seed-ofb`, `seed-cfb`
- `HMAC-MD5`, `HMAC-SHA1`, `hmacWithSHA256`, `hmacWithSHA512`
- `ecdsa-with-SHA224`, `ecdsa-with-SHA256`, `ecdsa-with-SHA384`, `ecdsa-with-SHA512`
- `AES-128-CTR`, `AES-192-CTR`, `AES-256-CTR`
- `AES-128-XTS`, `AES-256-XTS`
- `AES-128-CBC-HMAC-SHA1`, `AES-256-CBC-HMAC-SHA256`
- `RSASSA-PSS`, `RSAES-OAEP`, `MGF1`, `PSPECIFIED`
- Brainpool curve names (`brainpoolP160r1` ... `brainpoolP512t1`)
- Numerous GOST/CryptoPro/Cryptocom identifiers and parameter sets

X.509/PKIX extension labels are also present:
- `X509v3 Subject Directory Attributes`
- `X509v3 Issuing Distrubution Point` (sic in binary string)
- `X509v3 Certificate Issuer`
- `Any Extended Key Usage`
- `CT Precertificate SCTs`, `CT Precertificate Poison`, `CT Certificate SCTs`
- `jurisdictionLocalityName`, `jurisdictionCountryName`

Interpretation: this chunk includes static object metadata used by ASN.1/OID lookup and textual formatting, likely from OpenSSL object tables (`obj_dat`-style content).

## 2) MIME/content-type and cert-validation strings

In-range strings include:
- `application/x-pkcs7-signature`
- `application/pkcs7-signature`
- `application/x-pkcs7-mime`
- `application/pkcs7-mime`
- `application/ocsp-request`
- `unsupported certificate purpose`
- `application verification failure`
- `Unsupported extension feature`
- `name constraints minimum and maximum not supported`
- `unsupported name constraint type`
- `unsupported or invalid name constraint syntax`
- `unsupported or invalid name syntax`

These indicate support code paths for PKCS7/S/MIME content typing and X.509 verification diagnostics.

## 3) Embedded source path / assert literals (strong provenance clues)

This chunk contains plain strings naming OpenSSL source files and runtime assertions, e.g.:
- `crypto/objects/obj_dat.c`
- `crypto/objects/obj_lib.c`
- `crypto/evp/evp_pbe.c`
- `crypto/evp/p5_crpt.c`
- `crypto/evp/p5_crpt2.c`
- `crypto/asn1/a_object.c`
- `crypto/asn1/a_int.c`
- `crypto/asn1/x_x509.c`
- `crypto/asn1/tasn_new.c`
- `crypto/asn1/tasn_enc.c`

Representative in-range assertion strings:
- `EVP_CIPHER_key_length(cipher) <= (int)sizeof(md_tmp)`
- `EVP_CIPHER_iv_length(cipher) <= 16`
- `keylen <= sizeof key`
- `pp == NULL || *pp != NULL`
- `ctx->digest->md_size <= EVP_MAX_MD_SIZE`
- `ctx->cipher->block_size == 1 || ctx->cipher->block_size == 8 || ctx->cipher->block_size == 16`
- `EVP_CIPHER_CTX_iv_length(ctx) <= (int)sizeof(ctx->iv)`
- `ctx->buf_off + i < (int)sizeof(ctx->buf)`
- `ctx->length <= (int)sizeof(ctx->enc_data)`

Interpretation: binary was compiled with enough symbols/strings retained to expose defensive bounds checks and OpenSSL file provenance; this helps attribute dependencies and potential behavior classes even without disassembly.

## 4) Structured numeric tables and address-like arrays

A substantial later portion of the chunk contains repeating 8-byte stride patterns and low-entropy tabular data consistent with:
- relocation/indirection tables,
- function/data pointer arrays,
- index/dispatch metadata.

Entropy scan (4 KiB windows) inside this chunk:
- max around `7.53` bits/byte (compressed/opaque-like regions)
- min reaches `0.0` in at least one window (padding/zero regions)
- long tail of windows around `~2.3-2.5` bits/byte (highly structured tables)

This supports the conclusion that the back section is machine-structured metadata rather than high-level text logic.

## Control Flow (Inferred From This Chunk Only)

Direct control-flow instructions are not decoded here, but visible strings imply these functional flows are present in linked code reachable elsewhere in the binary:
- ASN.1 object parsing/serialization (`a_object`, `a_int`, `tasn_new`, `tasn_enc`).
- X.509 certificate object composition (`x_x509`) and extension handling.
- EVP password-based encryption/decryption helpers (`evp_pbe`, `p5_crpt`, `p5_crpt2`).
- Verification/error paths that reject unsupported certificate features and malformed name constraints.

Important: these are dependency-informed flow hints, not a claim that this byte range alone contains executable basic blocks for each routine.

## Dependencies

Observed dependency signals in this chunk:
- **OpenSSL crypto core** (objects/OIDs, ASN.1, EVP, X.509 verification surfaces).
- PKCS7/S/MIME content handling labels.
- Support for multiple cipher/hash families (AES, Camellia, SEED, RC4-HMAC-MD5, GOST variants, Whirlpool, etc.).

Given this is a shim test artifact (`*.msft2011.efi`), these dependencies likely underpin signature/certificate parsing and policy checks needed for secure boot trust decisions, with actual policy orchestration outside this chunk.

## Risks / Security-Relevant Notes

From in-range evidence:
- Large cryptographic surface area is present (many algorithms/OIDs), increasing parser/compatibility complexity.
- Strings explicitly noting unsupported certificate/constraint features suggest intentional fail-closed checks, but also indicate potential edge-case rejection behavior that can affect interoperability.
- Presence of many legacy algorithm identifiers (e.g., MD5/HMAC-MD5, RC4-HMAC-MD5, older GOST sets) does not prove active acceptance in trust policy; could be dormant or generic library capability.
- Structured pointer/relocation-like tables in this chunk are sensitive to memory corruption classes if upstream bounds checks fail elsewhere.

## Unresolved Cross-Chunk References

Items requiring neighboring chunk context to resolve confidently:
- Actual use sites of the visible OpenSSL routines (call graph and entrypoints not reconstructable from this chunk alone).
- Whether legacy algorithms are enabled for verification decisions vs merely present in global tables.
- Exact section mapping (`.rdata`/`.pdata`/reloc/etc.) needs PE/COFF header context likely in other chunks.
- Relationship of these tables to shim-specific secure boot logic (MOK/DB/DBX handling) is not visible here.

## Evidence Highlights (Offsets in full file)

- OID/algorithm name table starts visible near `0x000C0002`.
- Assertion and crypto path strings cluster around `0x000C40A0` onward.
- Certificate verification diagnostic strings visible around `0x000C8AB8` to `0x000C8E50`.
- FAQ/support URL string observed near `0x000CA187`.
- Extensive pointer-like/tabular region dominates later chunk (roughly upper half of this byte range).

## Analyst Notes

- This chunk is primarily **supporting crypto metadata and structural tables**, not human-readable business logic.
- Findings are intentionally bounded to the provided byte range and should be merged with adjacent chunk reports for full-file behavioral conclusions.
