### `sources/security/openssl/crypto/objects/obj_dat.h` (chunk `chunk-05293e68b9ae-00002-of-00002`)

- **Purpose**: This chunk is a large static OID/object registry table for OpenSSL’s object subsystem. It encodes mappings between internal object IDs (NIDs), textual names, and ASN.1 OID arcs.
- **Important symbols/configuration**:
  - `#define NUM_LN 1493` with `ln_objs[]`: long-name lookup table (NID-indexed entries for long object names).
  - `#define NUM_OBJ 1350` with `obj_objs[]`: core object table mapping `OBJ_*` identifiers to OID arc sequences (shown in comments).
  - The chunk includes many modern and legacy identifiers (e.g., `ML-DSA`, `ML-KEM`, `SLH-DSA`, `HKDF-*`, `SM2/SM3/SM4`, `GOST`, `TCG`, plus older MD2/MD4/DES/RC4-era entries).
- **Dependencies**: Relies on consistent NID numbering and related object metadata/macros in the OpenSSL objects subsystem; consumed by object lookup/parsing paths used by X.509/CMS/ASN.1 code.
- **Integration role**: Acts as the canonical data source for translating among OID bytes, `OBJ_*` symbols, and human-readable names across certificate handling, signature algorithm identification, CMS attributes, and policy extensions.
- **Risks**:
  - Table-index drift (`NUM_*` and array content mismatch) can corrupt lookups.
  - Alias-heavy namespace (synonyms/legacy names) can cause ambiguity if callers assume one-to-one naming.
  - Presence of deprecated algorithms increases misuse risk unless higher-level policy disables them.
- **Study notes**:
  - Treat as generated data, not logic code.
  - For debugging OID issues: trace `OID -> OBJ_* entry in obj_objs -> NID -> long/short name tables`.
  - In reviews, focus on added/changed NIDs and OID arcs, not formatting.
