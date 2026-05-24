# Research: sources/base-system/systemd/src/pcrlock/pcrlock.d/500-separator.pcrlock.d/600-0xffffffff.pcrlock

Source group: `group-008765-51a69b5cd1ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/pcrlock/pcrlock.d/500-separator.pcrlock.d/300-0x00000000.pcrlock`

- **Purpose**
  - Defines allowed PCR states (`records`) for PCR indices `0..6` when the separator payload is `0x00000000` (from filename), encoded as fixed digests per hash bank.
- **Important symbols/configuration**
  - Top-level key: `records` (array).
  - Per record: `pcr` + `digests`.
  - Hash banks included: `sha1`, `sha256`, `sha384`, `sha512`.
  - For each PCR index, digest values are identical within a given hash algorithm, indicating one canonical expected outcome per bank for this separator case.
- **Dependencies**
  - JSON schema expected by systemd `pcrlock` data loader/parser.
  - TPM PCR bank semantics (multiple hash algorithms active in parallel).
- **Integration role**
  - Acts as one policy fragment in `pcrlock.d/500-separator.pcrlock.d`, likely merged with sibling fragments to build a broader PCR lock policy.
  - Naming prefix `300-...` suggests ordered inclusion relative to other fragments in the same directory.
- **Risks**
  - Any digest mismatch (firmware/TPM behavior differences, bank enablement differences) will make policy evaluation fail for this branch.
  - Only PCRs `0..6` are covered here; if runtime expects additional PCRs, this fragment alone is insufficient.
- **Study notes**
  - This file is structurally symmetric across PCR indices; the key variable is hash algorithm.
  - Compare directly with `600-0xffffffff.pcrlock` to understand separator alternatives in policy branching.

### FILE: `sources/base-system/systemd/src/pcrlock/pcrlock.d/500-separator.pcrlock.d/600-0xffffffff.pcrlock`

- **Purpose**
  - Companion separator-state fragment for payload `0xffffffff` (from filename), providing alternate allowed PCR digest sets for PCR `0..6`.
- **Important symbols/configuration**
  - Same schema as above: `records` → `{ pcr, digests[] }`.
  - Same four hash banks (`sha1/256/384/512`), but digest values differ from the `0x00000000` file.
  - Digest values are again uniform across PCR indices within each hash bank.
- **Dependencies**
  - Same parser/schema dependency in systemd `pcrlock`.
  - Same TPM bank assumptions; consumers must interpret digest by matching both PCR index and hash algorithm.
- **Integration role**
  - Provides the alternate separator branch in the same ordered fragment set (`600-...`), likely evaluated/combined with other `.pcrlock` fragments to widen or structure acceptable boot-measurement states.
- **Risks**
  - If a platform never emits this separator path, this fragment may be dead policy surface and add complexity.
  - If ordering/merge semantics are strict, incorrect precedence between `300-...` and `600-...` could cause unintended acceptance/rejection.
- **Study notes**
  - Useful pair for understanding how `pcrlock` models multiple valid separator outcomes without changing schema.
  - The primary analytical dimension is **which separator variant is accepted**, not per-PCR variability (none present in this data).

