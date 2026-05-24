# Research: sources/base-system/systemd/src/tpm2-setup/nvpcr/cryptsetup.nvpcr.in

Source group: `group-008865-b118627b635e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/tpm2-setup/nvpcr/cryptsetup.nvpcr.in`
**Purpose**
Defines one TPM2 NV-PCR profile entry named `cryptsetup`, likely for measurements related to disk unlock/cryptsetup state.

**Important symbols/configuration**
- `name`: `"cryptsetup"` (identifier used by tooling/policy)
- `algorithm`: `"sha256"` (fixed digest algorithm)
- `nvIndex`: `{{TPM2_NVPCR_BASE + 1}}` (template expression; offset `+1`)
- `priority`: `700` (highest among the three provided files)

**Dependencies**
- Template substitution of `TPM2_NVPCR_BASE` during build/config generation.
- TPM2/NV index management logic elsewhere in systemd’s `tpm2-setup` flow.

**Integration role**
Contributes one generated JSON config unit in the NV-PCR set; the `+1` offset suggests a coordinated index layout across multiple `.nvpcr.in` files.

**Risks**
- NV index collision if `TPM2_NVPCR_BASE` or adjacent offsets overlap with other policies.
- Hardcoded `sha256` may limit flexibility if platform policy moves to another algorithm.
- Priority semantics are external; incorrect ordering assumptions could affect behavior.

**Study notes**
- Confirm where `.nvpcr.in` files are rendered and consumed.
- Verify what `priority` controls (execution order, conflict resolution, or selection).

---

## `sources/base-system/systemd/src/tpm2-setup/nvpcr/hardware.nvpcr.in`
**Purpose**
Defines NV-PCR profile entry `hardware`, likely representing hardware/platform measurement state.

**Important symbols/configuration**
- `name`: `"hardware"`
- `algorithm`: `"sha256"`
- `nvIndex`: `{{TPM2_NVPCR_BASE + 0}}` (base index anchor)
- `priority`: `500` (middle priority in this group)

**Dependencies**
- Same template pipeline for `TPM2_NVPCR_BASE`.
- Shared TPM2 policy/index namespace with sibling entries.

**Integration role**
Acts as the base (`+0`) member of this index set, indicating this file may establish the first reserved NV index in the group.

**Risks**
- Base index (`+0`) is most sensitive to global namespace clashes.
- No schema/version fields in-file; compatibility checks must happen in consumer code.

**Study notes**
- Track any global map of reserved TPM NV indices in the repository.
- Validate whether `hardware` has mandatory presence relative to other entries.

---

## `sources/base-system/systemd/src/tpm2-setup/nvpcr/verity.nvpcr.in`
**Purpose**
Defines NV-PCR profile entry `verity`, likely tied to dm-verity/root integrity measurements.

**Important symbols/configuration**
- `name`: `"verity"`
- `algorithm`: `"sha256"`
- `nvIndex`: `{{TPM2_NVPCR_BASE + 2}}` (offset `+2`)
- `priority`: `300` (lowest among the three)

**Dependencies**
- Same templating and TPM2 setup machinery as other entries.
- Coordination with contiguous index offsets (`+0`, `+1`, `+2`) across this group.

**Integration role**
Completes a compact three-entry NV index block; lower priority suggests later/less-preferred handling, depending on consumer semantics.

**Risks**
- If consumers assume strict contiguous indices, missing one entry may break expectations.
- Priority differences may become brittle if additional profiles are inserted without revisiting ordering.

**Study notes**
- Check whether priority is sorted ascending or descending at runtime.
- Identify where `name` values are referenced in policy binding or CLI options.

