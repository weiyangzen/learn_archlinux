# Research: sources/base-system/efivar/tests/machine2/annotations/dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt

Source group: `group-002012-1f38c2d8d343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotated parse fixture for a `KEK` UEFI variable payload (EFI Signature List format).
- **Important symbols/config:** One `esl[0]` with `signature_type={x509_cert}`, `signature_list_size=0x618`, `signature_size=1532`, owner GUID labeled `{microsoft}`.
- **Dependencies:** UEFI `EFI_SIGNATURE_LIST`/`EFI_SIGNATURE_DATA` structure parsing plus ASN.1/X.509 decoding.
- **Integration role:** Golden reference for machine2 tests validating certificate-list decoding from raw variable bytes.
- **Risks:** Embedded cert validity ends **2026-06-24** (close to current date), so tests tied to validity semantics may become brittle.
- **Study notes:** Cert subject shows Microsoft KEK CA chain metadata (issuer/subject and extension fields are present in full DER).

### `KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default-key counterpart annotation for `KEKDefault`.
- **Important symbols/config:** Byte-for-byte same parsed structure/values as `KEK` (`x509_cert`, same list and signature sizes, Microsoft owner GUID).
- **Dependencies:** Same ESL/X.509 parsing path as `KEK`.
- **Integration role:** Lets tests confirm default-variable decoding behavior matches active-variable format.
- **Risks:** Duplication can drift if one fixture updates and the other does not.
- **Study notes:** Same certificate timing/profile as `KEK` (including 2026-06-24 expiry).

### `PK-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotated `PK` variable fixture with platform key certificate.
- **Important symbols/config:** One `x509_cert` ESL; `signature_list_size=0x3cf`, `signature_size=947`; owner GUID labeled `{supermicro}`.
- **Dependencies:** ESL parser + DER X.509 parser.
- **Integration role:** Validates handling of OEM-owned PK material (non-Microsoft owner GUID).
- **Risks:** Assumes fixed certificate bytes; platform/vendor key rotations would require fixture refresh.
- **Study notes:** Cert CN is `SUPERMICRO PK CA 2018`; validity runs to **2033-12-20**.

### `PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default-variable fixture for `PKDefault`.
- **Important symbols/config:** Same single ESL/cert layout and sizes as `PK`; same Supermicro owner GUID.
- **Dependencies:** Same as `PK`.
- **Integration role:** Ensures parser behavior is identical for active and default PK stores.
- **Risks:** Redundant fixture maintenance burden.
- **Study notes:** Content appears identical to `PK` in this dataset.

### `db-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotated secure-boot allowlist database fixture (`db`) with multiple certificate entries.
- **Important symbols/config:** Four `x509_cert` ESL blocks (`esl[0..3]`), mixed owners `{microsoft}` and `{supermicro}`.
- **Dependencies:** Multi-ESL iteration logic, X.509 decode, GUID-owner labeling.
- **Integration role:** Exercises complex parsing (multiple lists, mixed issuers/subjects, varying sizes).
- **Risks:** Includes certs with differing lifetimes; one legacy root in this file is expired (**2020-05-30**), which can affect any validity-aware checks.
- **Study notes:** Contains Microsoft UEFI/Windows trust certs plus Supermicro product chain material in one variable image.

### `dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default allowlist database annotation (`dbDefault`).
- **Important symbols/config:** Same four-ESL mixed-cert composition as `db` (including Microsoft and Supermicro owners).
- **Dependencies:** Same multi-ESL and X.509 parsing path.
- **Integration role:** Baseline for OEM default db recovery/state comparisons in tests.
- **Risks:** Same stale-cert risk profile as `db`; duplication drift risk.
- **Study notes:** Content appears structurally and semantically identical to `db` fixture here.

### `dbr-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotated `dbr` variable fixture with a single certificate list.
- **Important symbols/config:** One `x509_cert` ESL; `signature_list_size=0x3cf`, `signature_size=947`; owner `{supermicro}`.
- **Dependencies:** Single-list ESL parse + X.509 decode.
- **Integration role:** Confirms parser path for `dbr`-named variable under the same security DB GUID namespace.
- **Risks:** If upstream semantics of `dbr` evolve, fixture meaning may lag while still parsing correctly.
- **Study notes:** Certificate payload matches the Supermicro PK CA style seen in `PK`.

### `dbrDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default fixture for `dbrDefault`.
- **Important symbols/config:** Same one-list Supermicro X.509 structure as `dbr`.
- **Dependencies:** Same as `dbr`.
- **Integration role:** Checks default-variable representation consistency for `dbr`.
- **Risks:** Duplicate fixture maintenance and potential silent divergence.
- **Study notes:** Appears identical to `dbr` in this corpus.

### `dbt-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotated `dbt` variable fixture containing one Microsoft certificate list.
- **Important symbols/config:** One `x509_cert` ESL; `signature_list_size=0x61d`, `signature_size=1537`; owner `{microsoft}`.
- **Dependencies:** ESL structure parsing + large DER cert decode.
- **Integration role:** Adds coverage for another secure-boot database variable name with different cert payload size/profile.
- **Risks:** Any parser assumptions that all db-family vars are hash lists (like `dbx`) would fail here.
- **Study notes:** Cert identifies Microsoft Root Certificate Authority 2010, validity to **2035-06-23**.

### `dbtDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default fixture annotation for `dbtDefault`.
- **Important symbols/config:** Same single Microsoft X.509 ESL and sizes as `dbt`.
- **Dependencies:** Same as `dbt`.
- **Integration role:** Verifies default dbt format parity with runtime dbt format.
- **Risks:** Duplicate artifact synchronization risk.
- **Study notes:** Appears identical to `dbt`.

### `dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotated denylist database fixture (`dbx`) using SHA-256 signatures.
- **Important symbols/config:** `signature_type={sha256}`; one ESL with `signature_list_size=0xe8c`, `signature_size=48` (16-byte owner + 32-byte hash), 77 hash entries, all owner `{microsoft}`.
- **Dependencies:** Binary digest-list parsing (not X.509), index iteration across many `signature[n]` records.
- **Integration role:** Critical negative-trust-path fixture; validates hash-based revocation list decoding.
- **Risks:** Hash list can become outdated as new revocations are published; large fixed list is easy to corrupt by off-by-one parsing bugs.
- **Study notes:** Good fixture for boundary checks (first/last entry offsets and count math).

### `dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Default denylist annotation (`dbxDefault`).
- **Important symbols/config:** Same SHA-256 ESL layout as `dbx` (`0xe8c` list size, 48-byte entry records, 77 entries).
- **Dependencies:** Same hash-list parser path.
- **Integration role:** Ensures default blacklist parsing is consistent with active blacklist parsing.
- **Risks:** Same staleness and duplication risks as `dbx`.
- **Study notes:** Content appears equivalent to `dbx`, useful for default-vs-runtime comparison assertions.

