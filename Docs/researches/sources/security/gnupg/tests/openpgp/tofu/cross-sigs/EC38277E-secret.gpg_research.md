# Research: sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-secret.gpg

Source group: `group-026505-b7a78cea1165`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-1.gpg`
- **Purpose:** Baseline public key export for key **8B48C6BD871C2247** (`Spy R. Cow <spy@cow.de>`) before cross-signing/conflict steps.
- **Important symbols/config:** Primary key self-cert (`sigclass 0x13`), subkey binding (`sigclass 0x18`), RSA key/subkey packet layout.
- **Dependencies:** OpenPGP packet parser/importer in GnuPG test flow; paired with `EC38277E-*` fixtures.
- **Integration role:** Initial trust graph node B in TOFU cross-sign scenario.
- **Risks:** Binary blob; easy to mis-diff manually. If regenerated with different GnuPG defaults, packet ordering/timestamps may change and break deterministic tests.
- **Study notes:** `gpg --list-packets` shows no third-party certifications yet.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-1.txt`
- **Purpose:** Detached-style signed payload fixture (internally compressed + one-pass + literal `foo`) signed by key B.
- **Important symbols/config:** One-pass keyid `8B48C6BD871C2247`; data signature `sigclass 0x00`; no signer-UID subpacket.
- **Dependencies:** Verification path in GnuPG TOFU tests.
- **Integration role:** Baseline message verification before issuer UID disambiguation.
- **Risks:** `.txt` is actually binary OpenPGP data; tooling may treat it as text and corrupt it.
- **Study notes:** Created timestamp aligns with README’s first signing step.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-2.gpg`
- **Purpose:** Key B after reciprocal cross-signing with key A.
- **Important symbols/config:** Adds third-party certification (`sigclass 0x10`) from key **87DB2814EC38277E** onto B’s UID.
- **Dependencies:** Requires A/B key imports in test keyring for trust computation.
- **Integration role:** “Cross-signatures imported” phase artifact.
- **Risks:** Missing this file in sequence can make later trust/conflict expectations invalid.
- **Study notes:** Still single UID (`spy@cow.de`) at this stage.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-2.txt`
- **Purpose:** Message signed by key B with signer selected by email (`<spy@cow.de>`).
- **Important symbols/config:** Signature includes hashed subpacket 28 (“signer’s user ID”), unlike `-1.txt`.
- **Dependencies:** Parser/verifier handling issuer UID hints.
- **Integration role:** Exercises issuer-based signing identity resolution.
- **Risks:** If signer-UID subpacket handling regresses, this case may fail while `-1.txt` still passes.
- **Study notes:** Same keyid as `-1.txt`, but richer signature metadata.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-3.gpg`
- **Purpose:** Key B after adding conflicting UID `Spy R. Cow <spy@cow.com>`.
- **Important symbols/config:** Contains two UIDs on same key; new self-cert on `.com` UID; existing A certification remains on `.de` UID.
- **Dependencies:** TOFU identity conflict logic.
- **Integration role:** Introduces deliberate email collision with key A namespace.
- **Risks:** Central ambiguity fixture; wrong import order can change trust outcome.
- **Study notes:** This is the pre-resolution conflict state.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-3.txt`
- **Purpose:** Message signed with ambiguous email context (`<spy@cow.com>`) after conflict injection.
- **Important symbols/config:** One-pass/signature keyid is **87DB2814EC38277E** (key A), signer UID subpacket present.
- **Dependencies:** Verification + TOFU conflict reporting.
- **Integration role:** Used with corresponding B-side ambiguous message to trigger undefined trust checks.
- **Risks:** Name suggests B-series but signer keyid is A; easy to misinterpret.
- **Study notes:** Mirrors `EC38277E-3.txt` packet structure.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-4.gpg`
- **Purpose:** Key B after A signs B’s conflicting `.com` UID (conflict-resolution step).
- **Important symbols/config:** Adds A’s `sigclass 0x10` certification on `.com` UID; file includes both `.com` and `.de` UIDs/certs.
- **Dependencies:** Cross-cert import stage in README.
- **Integration role:** Final state expected to reduce/resolve TOFU conflict ambiguity.
- **Risks:** Multi-UID/multi-cert packet ordering is subtle; edits/regeneration can invalidate expected trust transitions.
- **Study notes:** Represents the “post-remediation” key material for B.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/871C2247-secret.gpg`
- **Purpose:** Secret key export for B (primary + secret subkey) for fixture generation/repro.
- **Important symbols/config:** Secret key packet tag 5; secret subkey tag 7; same keyid `8B48C6BD871C2247`.
- **Dependencies:** Only needed when reproducing signatures/exports, not normal verify-only runs.
- **Integration role:** Provenance/rebuild support for deterministic fixture recreation.
- **Risks:** Contains private key material (test-only). Must stay isolated from real keyrings/infrastructure.
- **Study notes:** Matches public-key structure in `871C2247-1.gpg`.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-1.gpg`
- **Purpose:** Baseline public key export for key **87DB2814EC38277E** (`Spy Cow <spy@cow.com>`), counterpart to B baseline.
- **Important symbols/config:** Self-cert (`0x13`), subkey binding (`0x18`), no cross-cert yet.
- **Dependencies:** Imported alongside B baseline for initial TOFU state.
- **Integration role:** Initial trust graph node A.
- **Risks:** Timestamp/packet drift if regenerated may affect fixture expectations.
- **Study notes:** Symmetric role to `871C2247-1.gpg`.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-1.txt`
- **Purpose:** Baseline signed `foo` message by key A.
- **Important symbols/config:** One-pass keyid `87DB2814EC38277E`; signature class `0x00`; no signer-UID subpacket.
- **Dependencies:** Basic signature verification path.
- **Integration role:** Control message before issuer and conflict cases.
- **Risks:** Binary content under `.txt` extension.
- **Study notes:** Digest prefix matches B baseline pattern (`97 90`) because payload/time alignment is similar.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-2.gpg`
- **Purpose:** Key A after receiving cross-signature from key B.
- **Important symbols/config:** Adds B’s certification (`sigclass 0x10`) to A UID.
- **Dependencies:** Requires B key availability for cert interpretation.
- **Integration role:** Reciprocal half of cross-sign import stage.
- **Risks:** If this file is skipped while B side is imported, test state becomes asymmetric.
- **Study notes:** Counterpart to `871C2247-2.gpg`.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-2.txt`
- **Purpose:** A-signed message using email selector (`<spy@cow.com>`) with signer UID subpacket.
- **Important symbols/config:** Hashed subpacket 28 included; keyid remains A.
- **Dependencies:** Issuer UID parsing and TOFU association.
- **Integration role:** Issuer-explicit message case for A side.
- **Risks:** May pass cryptographically but fail identity trust logic under regression.
- **Study notes:** Generated in README “Again, but with an issuer” phase.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-3.txt`
- **Purpose:** Ambiguity-phase message fixture signed as `<spy@cow.com>` after B gains conflicting UID.
- **Important symbols/config:** Same packet characteristics as `871C2247-3.txt` (keyid A + signer UID subpacket).
- **Dependencies:** Conflict-state key imports, TOFU trust-status checks.
- **Integration role:** Used in README with `TRUST_UNDEFINED` grep checks.
- **Risks:** Filename implies A-series “3”, but semantic meaning depends on B’s UID conflict introduction.
- **Study notes:** Critical for validating trust downgrade behavior.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/EC38277E-secret.gpg`
- **Purpose:** Secret key export for A (primary + secret subkey) for reproducibility.
- **Important symbols/config:** Secret packets for keyid `87DB2814EC38277E`; aligns with public A key.
- **Dependencies:** Needed only for local regeneration of fixtures.
- **Integration role:** Supports provenance of signed message and key-export artifacts.
- **Risks:** Test private material should never be reused operationally.
- **Study notes:** Structural twin of `871C2247-secret.gpg` for A side.

### `sources/security/gnupg/tests/openpgp/tofu/cross-sigs/README`
- **Purpose:** Authoritative recipe to generate all fixtures and run the trust-model scenario.
- **Important symbols/config:**  
  - `KEYIDA=...EC38277E` (A), `KEYIDB=...871C2247` (B)  
  - `trust-model tofu+pgp` in isolated `gpg.conf`  
  - Steps: baseline export/sign -> cross-sign -> conflicting UID add -> corrective cross-sign.
- **Dependencies:** GnuPG commands: `--quick-gen-key`, `--quick-sign`, `--quick-adduid`, `--verify`, `--status-fd`.
- **Integration role:** Defines expected progression for TOFU conflict creation and resolution used by test fixtures.
- **Risks:** Recipe assumes clean, isolated home directory; running in an existing trusted keyring can invalidate expected trust outputs.
- **Study notes:** Best entry point to understand fixture chronology; packet timestamps in artifacts match 2016-10-11 sequence from this script.

