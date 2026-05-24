# Research: sources/gaming/wine/libs/compiler-rt/lib/builtins/x86_64/chkstk2.S

Source group: `group-020034-b12f43565d57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/compiler-rt/lib/builtins/x86_64/chkstk.S`

**Purpose**
- Implements `___chkstk_ms` for x86_64 Windows ABI behavior: probe stack memory in page-size steps before large stack growth, without directly changing `%rsp`.
- Matches note in file: MSVC/Cygming-style variant preserves `%rax` semantics for caller-side stack adjustment.

**Important symbols / configuration**
- Guarded by `#ifdef __x86_64__`.
- Exports `___chkstk_ms` via `DEFINE_COMPILERRT_FUNCTION(...)` / `END_COMPILERRT_FUNCTION(...)` (from `assembly.h`).
- Uses hard-coded probe step `0x1000` (4 KiB).
- Uses `%rax` as requested allocation size, `%rcx` as probe pointer scratch (saved/restored).

**Dependencies**
- `../assembly.h` macro layer (symbol decoration, section/function directives).
- Windows stack guard-page model (probe required to avoid skipping guard page on big stack moves).

**Integration role**
- Low-level compiler-rt builtin used by generated code/toolchains targeting Windows x64 conventions.
- Complements other stack-probe entrypoints (`___chkstk`, `__alloca`) with the MS-specific “does not adjust `%rsp` itself” contract.

**Risks / edge considerations**
- Assumes 4 KiB page granularity; behavior is tuned for typical Windows guard-page handling.
- ABI-sensitive: register preservation and exact stack layout assumptions are critical.
- Architecture-gated only; wrong inclusion on non-x86_64 would be invalid.

**Study notes**
- Key distinction: this variant probes only; caller performs final stack pointer movement.
- Probe loop pattern: decrement temp pointer by page, touch memory with `test %rcx,(%rcx)`.


## FILE: `sources/gaming/wine/libs/compiler-rt/lib/builtins/x86_64/chkstk2.S`

**Purpose**
- Implements `___chkstk` and `__alloca` for x86_64 Windows-style stack probing.
- Probes from current stack to target in 4 KiB increments, then *installs* new `%rsp` itself and returns.

**Important symbols / configuration**
- Guarded by `#ifdef __x86_64__`.
- Exports:
  - `__alloca`: moves Windows x64 arg (`%rcx`) to `%rax`, then falls through.
  - `___chkstk`: shared implementation.
- Probe step `0x1000`.
- Contract comment: preserves all registers except `%rsp` and flags.
- Return path rewrites stack/return address manually:
  - computes old return-address pointer,
  - sets new `%rsp`,
  - restores `%rcx`,
  - re-pushes return address,
  - restores `%rax` delta semantics.

**Dependencies**
- `../assembly.h` function macros.
- Windows x64 calling convention (argument in `%rcx`, stack probe semantics).

**Integration role**
- Core builtin path when compiler emits `___chkstk` / `_alloca` calls for large dynamic stack allocations.
- Provides executable ABI glue between compiler-generated prolog needs and OS guard-page requirements.

**Risks / edge considerations**
- Highly fragile control-flow/stack choreography; minor edits can break unwind/return correctness.
- Hard-coded 4 KiB probing assumption.
- Must stay aligned with caller/compiler expectations for preserved registers and `%rax` meaning.

**Study notes**
- Compare with `___chkstk_ms`: this file’s `___chkstk` actively updates `%rsp`; `___chkstk_ms` does not.
- `__alloca` is a thin ABI adapter into the shared probing routine.

