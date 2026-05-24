### `sources/security/openssl/include/openssl/obj_mac.h` (CHUNK `chunk-93567acc60ca-00002-of-00002`)

- **Purpose**
  - This chunk is the tail of OpenSSL’s OID macro table: it maps object identifiers to short names (`SN_*`), long names (`LN_*`), numeric IDs (`NID_*`), and OID composition macros (`OBJ_*`).
  - It is declaration/registry data, not algorithm implementation.

- **Important symbols in this chunk**
  - Large **TCG attestation/certificate/trait** namespace block (`tcg_at_*`, `tcg_kp_*`, `tcg_ce_*`, `tcg_tr_*`, `tcg_tr_cat_*`, etc.), NIDs roughly `1361..1453`.
  - **NIST PQC KEM OIDs**:
    - `ML_KEM_512` (`NID 1454`)
    - `ML_KEM_768` (`NID 1455`)
    - `ML_KEM_1024` (`NID 1456`)
  - **Deprecated compatibility aliases** under `#ifndef OPENSSL_NO_DEPRECATED_3_0`:
    - TC26 GOST alias macros mapping old names to newer canonical names.
    - `grasshopper_*` aliases mapped to `kuznyechik_*`.

- **Configuration / conditional behavior**
  - `OPENSSL_NO_DEPRECATED_3_0` controls whether old alias names are exposed.
  - If deprecated APIs are disabled, only canonical symbol names remain visible.

- **Dependencies and integration role**
  - Depends on earlier `OBJ_*` base arcs defined earlier in the same header (for example `OBJ_tcg_*`, `OBJ_nistAlgorithms`).
  - Consumed across OpenSSL object/ASN.1/X.509 paths via NID/OID lookups; these macros are key glue for certificate extension parsing, policy identifiers, and algorithm identifier handling.

- **Risks**
  - NID/OID mapping is ABI/API-sensitive; accidental edits can break object resolution or compatibility.
  - Alias-heavy deprecated section can cause naming confusion during migration (old vs canonical names).
  - Chunk starts mid-stream (first line appears truncated), so full-context validation requires the complete file.

- **Study notes**
  - Treat this file as generated registry data (dense, repetitive macro structure and formatting markers suggest generation); avoid ad-hoc manual edits unless you also update the upstream object-definition source in this OpenSSL tree.
  - For behavior impact, follow usages of `OBJ_txt2nid`, `OBJ_nid2obj`, and X.509 extension handling paths that rely on these NIDs.
