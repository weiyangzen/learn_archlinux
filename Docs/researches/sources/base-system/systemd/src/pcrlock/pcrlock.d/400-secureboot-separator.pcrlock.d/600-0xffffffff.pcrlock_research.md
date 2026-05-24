# Research: sources/base-system/systemd/src/pcrlock/pcrlock.d/400-secureboot-separator.pcrlock.d/600-0xffffffff.pcrlock

Source group: `group-008764-131263eb1691`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/pcrlock/pcrlock.d/400-secureboot-separator.pcrlock.d/300-0x00000000.pcrlock`

**Purpose**
- Defines one `pcrlock` record for PCR 7 with a fixed digest set, likely representing a boundary/sentinel state in the Secure Boot separator policy layer (from directory/name context).

**Important symbols / configuration**
- Top-level key: `records` (array).
- Single record:
  - `pcr: 7`
  - `digests`: `sha1`, `sha256`, `sha384`, `sha512` values for the same logical PCR state.
- File prefix `300-...` implies ordered merge behavior within `pcrlock.d`.

**Dependencies**
- Consumed by systemd `pcrlock` policy-loading logic (JSON schema compatibility required).
- Tied to TPM PCR semantics, specifically PCR 7 usage for Secure Boot-related measurements.
- Depends on hash algorithm support in the policy consumer.

**Integration role**
- Acts as one selectable/acceptable PCR 7 value set inside `400-secureboot-separator.pcrlock.d`.
- Likely combined with sibling files to form a broader accepted-state matrix.

**Risks**
- Any digest change invalidates compatibility with previously expected PCR state.
- Including `sha1` may raise policy/compliance concerns in stricter environments.
- Misordering/renaming drop-in files can alter effective merged policy.

**Study notes**
- Verify how systemd merges multiple `.pcrlock` fragments and whether ordering (`300-`) is semantic or just conventional.
- Confirm why this sentinel value is required in the Secure Boot separator set (check nearby policy docs/code comments).

---

### FILE: `sources/base-system/systemd/src/pcrlock/pcrlock.d/400-secureboot-separator.pcrlock.d/600-0xffffffff.pcrlock`

**Purpose**
- Defines another fixed PCR 7 digest set in the same Secure Boot separator drop-in set, likely the complementary sentinel/state to `0x00000000` (based on filename).

**Important symbols / configuration**
- Same schema shape:
  - `records[0].pcr = 7`
  - `records[0].digests` with `sha1`/`sha256`/`sha384`/`sha512`.
- File prefix `600-...` places it later than `300-...` in lexical order.

**Dependencies**
- Same parser/schema dependency on systemd `pcrlock`.
- Same TPM PCR 7 and hash algorithm dependencies.

**Integration role**
- Provides an additional accepted PCR 7 state in `400-secureboot-separator.pcrlock.d`.
- Together with sibling separator fragments, broadens policy to tolerate multiple known separator measurements.

**Risks**
- If this state is unnecessary or overly broad, it could weaken strict attestation gating.
- Manual digest editing is high risk (format-valid but semantically wrong policies).
- Cross-algorithm consistency matters; mismatched digest sets can cause unexpected policy mismatch.

**Study notes**
- Compare effective policy result with and without this fragment to confirm necessity.
- Trace where “secureboot-separator” is referenced in build/install paths to understand runtime impact.

