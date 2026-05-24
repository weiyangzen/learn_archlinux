# Research: sources/base-system/efivar/tests/machine3/annotations/KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt

Source group: `group-002014-3b2790a24ddc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/tests/machine3/annotations/KEK-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for the `KEK` UEFI variable (Key Exchange Keys), showing parsed `EFI_SIGNATURE_LIST` layout and embedded cert bytes.
- **Important symbols/config:**
  - `signature_type` is X.509 (`a159c0a5-e494-a74a-87b5-ab155c2bf072`) for all 3 ESLs.
  - `esl[0]` owner `{asus}` with “ASUSTeK MotherBoard KEK Certificate”.
  - `esl[1]` owner `{microsoft}` with Microsoft KEK CA chain material.
  - `esl[2]` owner `{canonical}` with Canonical Master CA.
  - All `signature_header_size = 0`; one signature per list.
- **Dependencies:** UEFI authenticated variable format, `EFI_SIGNATURE_LIST`/`EFI_SIGNATURE_DATA`, ASN.1 DER X.509 parsing assumptions in efivar test tooling.
- **Integration role:** Golden output for parser/decoder tests validating multi-entry KEK decoding (offsets, sizes, owners, DER payload boundaries).
- **Risks:** Brittle to formatting/parser-output changes (offsets and labels must match exactly); stale cert corpus may not reflect current platform defaults.
- **Study notes:** Good specimen for understanding KEK composition across OEM + Microsoft + distro key material.

### `sources/base-system/efivar/tests/machine3/annotations/KEKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for `KEKDefault` (factory/default KEK set).
- **Important symbols/config:** Byte structure and ESL content appear identical to `KEK` in this fixture set (same 3 X.509 lists: ASUS, Microsoft, Canonical).
- **Dependencies:** Same as `KEK`; relies on deterministic annotation rendering.
- **Integration role:** Verifies default-variable path parsing separately from runtime variable path, even when payloads match.
- **Risks:** Duplication can drift if one fixture is updated and the paired default fixture is not.
- **Study notes:** Keep paired with `KEK` during updates; diffing these two is a quick sanity check.

### `sources/base-system/efivar/tests/machine3/annotations/PK-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for `PK` (Platform Key), root of secure-boot ownership.
- **Important symbols/config:**
  - Single ESL, X.509 type.
  - Owner `{asus}`.
  - Cert CN indicates “ASUSTeK MotherBoard PK Certificate”.
  - `signature_list_size=0x376`, `signature_size=858`, `signature_header_size=0`.
- **Dependencies:** Same UEFI signature-list structure parsing and DER boundary handling.
- **Integration role:** Minimal-case PK decode test (single list, single cert) with precise offsets.
- **Risks:** Any parser refactor that changes list-size/math presentation can break fixture comparison.
- **Study notes:** Useful baseline before studying larger multi-ESL variables (`db`, `KEK`).

### `sources/base-system/efivar/tests/machine3/annotations/PKDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for `PKDefault` (factory/default platform key).
- **Important symbols/config:** Appears byte-identical to `PK` here (single ASUS X.509 PK cert).
- **Dependencies:** Same as `PK`.
- **Integration role:** Confirms separate handling path for default PK variable naming/GUID lookup.
- **Risks:** Redundant fixtures increase maintenance burden if one side is edited independently.
- **Study notes:** Treat as a lockstep pair with `PK` unless test intent explicitly diverges.

### `sources/base-system/efivar/tests/machine3/annotations/db-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotation fixture for `db` allowlist (EFI image/security database).
- **Important symbols/config:**
  - Mixed signature types: first 5 ESLs are X.509; final ESL is SHA-256 hashes.
  - X.509 owners/certs include ASUS motherboard SW key, ASUS notebook SW key, Microsoft UEFI/Windows CA material, Canonical master CA.
  - `esl[5]` SHA-256 list (`2616c4c1-4c50-9240-aca9-41f936934328`), `signature_size=48`, 5 hash entries with zero GUID owner.
- **Dependencies:** UEFI image-security database schema plus parser support for both cert and digest signature lists.
- **Integration role:** High-value mixed-type regression fixture for db parsing, entry counting, and per-entry owner/data slicing.
- **Risks:** Most complex file in group; easiest place for off-by-one/offset regressions; semantic interpretation of zero owner GUID hashes may vary across tooling.
- **Study notes:** Use this to validate parser behavior across type-switch boundaries (`x509` -> `sha256`) and multi-vendor trust anchors.

### `sources/base-system/efivar/tests/machine3/annotations/dbDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for `dbDefault` (factory/default allowlist).
- **Important symbols/config:** Content appears equivalent to `db` fixture: same 6 ESL blocks (5 X.509 + 1 SHA-256), same owners and sizes.
- **Dependencies:** Same parsing stack as `db`.
- **Integration role:** Verifies default-variable decode path for the global-variable GUID namespace variant.
- **Risks:** Potential confusion because `db` and `dbDefault` use different variable GUID namespaces in filenames but effectively same payload in this sample.
- **Study notes:** Cross-checking this file against `db` helps isolate namespace-handling bugs from payload-decoding bugs.

### `sources/base-system/efivar/tests/machine3/annotations/dbx-d719b2cb-3d3a-4596-a3bc-dad00e67656f.txt`
- **Purpose:** Annotation fixture for `dbx` denylist/revocation database.
- **Important symbols/config:**
  - One large SHA-256 ESL (`list_size=0xE8C`, `signature_size=48`, `header_size=0`).
  - Owner GUID for entries is `{microsoft}`.
  - Contains many hash entries (`signature[0]` through `signature[76]` in shown data).
- **Dependencies:** Parser support for large digest lists and stable index/offset rendering.
- **Integration role:** Stress/regression fixture for high-cardinality revocation lists.
- **Risks:** Large static blob is hard to review manually; truncation or accidental reordering can silently alter security semantics while still looking structurally valid.
- **Study notes:** Best file for testing performance and correctness of iteration over many `EFI_SIGNATURE_DATA` records.

### `sources/base-system/efivar/tests/machine3/annotations/dbxDefault-8be4df61-93ca-11d2-aa0d-00e098032b8c.txt`
- **Purpose:** Annotation fixture for `dbxDefault` (factory/default revocation list).
- **Important symbols/config:** Appears equivalent to `dbx` sample: single large SHA-256 ESL with Microsoft-owned hash entries.
- **Dependencies:** Same as `dbx`; especially sensitive to deterministic formatting.
- **Integration role:** Validates default-variable decode path for dbx while preserving large-list behavior coverage.
- **Risks:** Duplicate-large-fixture maintenance overhead; easy to miss drift between `dbx` and `dbxDefault`.
- **Study notes:** Keep synced with `dbx` unless intentionally modeling different platform defaults.

