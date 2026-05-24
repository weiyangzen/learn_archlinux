# Research: sources/base-system/glibc/sysdeps/loongarch/lp64/Implies-after

Source group: `group-002765-14e65653ead1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/loongarch/lp64/Implies-after`

**Purpose**
- Declares a post-selection sysdeps implication for LoongArch `lp64` by listing `wordsize-64`.
- In glibc’s sysdeps resolution flow, `Implies-after` entries are used to append/activate additional sysdeps directories after base matching.

**Important symbols / configuration**
- `wordsize-64`: the only token in this file; it selects 64-bit word-size behavior/config fragments.

**Dependencies**
- Depends on glibc build machinery that parses `Implies-after` files during sysdeps directory ordering.
- Indirectly ties LoongArch `lp64` ABI selection to generic 64-bit word-size definitions.

**Integration role**
- Acts as a bridge from architecture+ABI-specific path (`loongarch/lp64`) to shared 64-bit sysdeps content.
- Helps ensure consistent type sizes/ABI assumptions across the LoongArch LP64 build.

**Risks**
- If removed or changed, build may pick incorrect word-size defaults, causing ABI/type-size mismatches.
- Because it is a single-line config hook, mistakes are easy to overlook but can have broad downstream effects.

**Study notes**
- Verify alongside neighboring sysdeps files (`Implies`, `Implies-before`, ABI-specific dirs) to confirm ordering semantics.
- For comparison, check equivalent files in other 64-bit arch sysdeps trees to validate pattern consistency.

