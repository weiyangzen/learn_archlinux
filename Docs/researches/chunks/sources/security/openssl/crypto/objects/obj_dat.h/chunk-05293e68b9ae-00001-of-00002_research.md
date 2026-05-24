## `sources/security/openssl/crypto/objects/obj_dat.h` (chunk `00001/00002`)

### Purpose
- Auto-generated OpenSSL object database header (`obj_dat.pl`), not hand-maintained.
- Defines core ASN.1 OID metadata used to map between OID bytes, numeric IDs (`NID_*`), short names, and long names.
- This chunk contains the start of the canonical object tables, including many legacy, modern, and PQC-related identifiers.

### Important symbols / configuration
- `static const unsigned char so[9582]`: serialized DER OID byte pool; entries are addressed by offset (e.g., `&so[4508]`).
- `#define NUM_NID 1502` and `static const ASN1_OBJECT nid_objs[NUM_NID]`: primary NID-indexed object table (`sn`, `ln`, `nid`, `length`, `data`).
- `#define NUM_SN 1493` and `static const unsigned int sn_objs[NUM_SN]`: short-name lookup index table (appears sorted by short name, values point into `nid_objs`).
- Many `NID_*` entries have explicit OID bytes; some rows are placeholders (`{ NULL, NULL, NID_undef }`) or name-only aliases without inline OID payload in that row.

### Dependencies
- Includes:
  - `<openssl/asn1.h>`
  - `<openssl/objects.h>`
  - `<crypto/asn1.h>`
- Depends on externally defined `NID_*` constants and `ASN1_OBJECT` type layout.

### Integration role
- Central static data backing OpenSSL object lookup/translation paths in the objects subsystem.
- Enables conversion workflows like name ↔ NID ↔ OID bytes used by X.509, CMS/S/MIME, PKCS, TLS, and algorithm selection code.
- Serves as a compatibility anchor: old and new algorithm/object identifiers are co-located in one generated registry.

### Risks
- Manual edits are unsafe and will be overwritten by regeneration.
- Integrity is highly sensitive: mismatched OID offsets/lengths or broken index ordering would corrupt object resolution globally.
- Contains deprecated/legacy algorithms (e.g., MD2/MD4/RC4/DES families) alongside modern ones; policy enforcement must happen elsewhere.
- NID ordering/count changes can affect ABI/API assumptions in dependent code if not coordinated.
- This is only chunk 1/2, so full table completeness and related lookup tables are not visible here.

### Study notes
- Validate three-way consistency when auditing: `so` offset/length ↔ `nid_objs` row ↔ `sn_objs` index.
- Useful anchor points in this chunk:
  - Early PKCS/X.509 core objects.
  - Mid/late additions for SHA-3, SM2/SM3/SM4, GOST/TC26, RPKI, TCG traits.
  - PQC-era OIDs (`ML-KEM`, `ML-DSA`, `SLH-DSA`) near the end of `so` and `nid_objs`.
- For deeper understanding, pair this with the second chunk and the generator script `crypto/objects/obj_dat.pl`.
