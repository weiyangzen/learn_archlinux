# Research: sources/base-system/systemd/src/pcrlock/pcrlock.d/700-action-efi-exit-boot-services.pcrlock.d/300-present.pcrlock

Source group: `group-008766-c6d7848ebc95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/pcrlock/pcrlock.d/700-action-efi-exit-boot-services.pcrlock.d/300-present.pcrlock`

- **Purpose**: Defines allowed TPM PCR policy records for the “EFI ExitBootServices action present” case (inferred from directory + filename).  
- **Important symbols/config**:
  - Top-level `records` array with **2 entries**.
  - Each entry targets `pcr: 5`.
  - Each entry carries digest values for `sha1`, `sha256`, `sha384`, `sha512`.
  - This is effectively a whitelist of acceptable PCR5 post-measurement states.
- **Dependencies**:
  - Consumer that parses `.pcrlock` JSON schema (`records[]`, `pcr`, `digests[]`, `hashAlg`, `digest`).
  - TPM/firmware measurement behavior for PCR5 during EFI boot flow.
  - Hash algorithm availability/selection in policy evaluation path.
- **Integration role**:
  - Works as one variant in `700-action-efi-exit-boot-services.pcrlock.d/`, likely selected/merged with other fragments to build final unlock/attestation policy.
- **Risks**:
  - Digest values are highly platform/firmware/path dependent; mismatch causes policy failure.
  - Firmware updates or boot-chain changes can invalidate these fixed digests.
  - Multi-algorithm entries reduce ambiguity, but policy may still fail if runtime algorithm set differs.
- **Study notes**:
  - Trace where this fragment is loaded/combined in `src/pcrlock`.
  - Confirm PCR5 semantics used by this repo’s policy generator/validator (vs. assumptions from TPM specs).
  - Compare with sibling fragments to understand selection precedence.

### `sources/base-system/systemd/src/pcrlock/pcrlock.d/700-action-efi-exit-boot-services.pcrlock.d/600-absent.pcrlock`

- **Purpose**: Represents the “action absent” variant with no accepted records.
- **Important symbols/config**:
  - JSON is `{"records":[]}` (explicit empty policy set).
- **Dependencies**:
  - Same schema/parser dependency as other `.pcrlock` files.
  - Policy combiner behavior for empty fragments (whether it means “no constraint added” or “deny all” depends on loader semantics).
- **Integration role**:
  - Complementary branch to `300-present.pcrlock`; likely used when ExitBootServices-related measurement is not expected/present.
- **Risks**:
  - Main ambiguity is semantic: empty `records` can be interpreted differently by different policy merge logic.
  - If interpreted as strict deny, it can brick unlock paths for this branch.
- **Study notes**:
  - Verify exact meaning of empty `records` in the systemd `pcrlock` evaluation code.
  - Check ordering/priority rules (`300-...` vs `600-...`) in fragment merge logic to avoid policy surprises.

