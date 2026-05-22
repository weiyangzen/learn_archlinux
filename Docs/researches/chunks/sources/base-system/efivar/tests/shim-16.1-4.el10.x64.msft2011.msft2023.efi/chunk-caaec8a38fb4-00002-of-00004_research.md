# Chunk Research Report

- Worker slot: 52
- Chunk id: `chunk-caaec8a38fb4-00002-of-00004`
- Source: `sources/base-system/efivar/tests/shim-16.1-4.el10.x64.msft2011.msft2023.efi`
- Byte range: `262144-524288`
- Chunk size: `262,144` bytes
- Chunk SHA-256: `ee4878a4fd62aeb5e43a93dd1d7c9634e619a32cff71c75a6c69e73300f322e1`

## Summary
This chunk is a dense x86-64 machine-code region from the signed EFI binary. It contains executable logic (not text/config sections), with frequent relative `call`/`jmp` instructions and many returns, but no stable human-readable API names or configuration strings in-range.

The slice starts at file offset `0x40000` and ends at `0x7ffff`. The tail ends with bytes `48 83`, indicating the final instruction is truncated at the chunk boundary and continues into the next chunk.

## Evidence Collected
- Exact slice length: `262,144` bytes (`0x40000`).
- Entropy (Shannon): `6.3969` (code-like mixed binary, not compressed blob, not plain text).
- Null-byte ratio: `25,526 / 262,144` (`9.74%`).
- Printable ASCII byte ratio: `93,180 / 262,144` (`35.55%`), but this is incidental opcode/immediate material.
- Long ASCII/UTF-16 strings:
  - ASCII runs `>=16` chars: `0`
  - UTF-16LE runs `>=8` chars: `0`
- Zero-fill/padding check:
  - Max contiguous zero run: `6` bytes
  - Zero runs `>=16`: `0`
  - Indicates no large padding blocks; code/data is densely packed across this range.

## Visible APIs / Config / Data
- Visible API identifiers: none recoverable in this slice (no symbol names, GUID text, protocol names, or function name strings).
- Visible config tokens: none (no key/value-like directives, filenames, or policy text found).
- Visible data characteristics:
  - Numerous immediate constants and stack-frame manipulations consistent with optimized compiled code.
  - Repeated prologue/epilogue byte patterns appear, but mostly in optimized/non-frame-pointer style.

Heuristic prologue/control markers observed in this chunk:
- `call rel32` opcode bytes (`0xE8`): `6,941`
- `jmp rel32` opcode bytes (`0xE9`): `2,105`
- `ret` (`0xC3`): `2,502`
- `ret imm16` (`0xC2`): `537`
- `push rbp` (`0x55`): `1,411`
- `push rbx` (`0x53`): `1,282`
- Pattern `41 57 41 56 41 55 41 54 55 53` (multi-register save prologue style): `45` hits

## Control Flow
Control-flow reconstruction here is heuristic (raw bytes without symbols), but strongly indicates a large executable logic region:

- Valid relative call targets (within file bounds):
  - Inside this chunk: `3,641`
  - Outside this chunk: `2,848`
  - Invalid/out-of-file decodes: `452` (expected in raw-byte scanning due occasional non-opcode alignment)
- Valid relative jump targets (within file bounds):
  - Inside this chunk: `1,365`
  - Outside this chunk: `422`
  - Invalid/out-of-file decodes: `318`

Outside-target directionality (valid targets):
- Calls to earlier file offsets (before this chunk): `2,631`
- Calls to later file offsets (after this chunk): `217`
- Jumps to earlier offsets: `419`
- Jumps to later offsets: `3`

Interpretation:
- This chunk relies heavily on helper/subroutine code located before offset `0x40000`.
- There are still forward dependencies into later file regions, but significantly fewer than backward references.
- The very end of this chunk is not a semantic endpoint (instruction truncation + forward control references).

## Dependencies
Inferred dependency hot-spots from repeated valid outside-call targets (file offsets):
- High-frequency pre-chunk targets: `0x3902b` (521), `0x36ab4` (252), `0x38722` (213), `0x3872d` (195), `0x36885` (165), `0x3790b` (92), `0x3a1dd` (86).
- Forward (post-chunk) recurrent targets include: `0x821d5` (113), `0x82135` (46), `0x82274` (seen in samples).

These look like central internal routines/thunks reused by many call sites in this code region. Without symbol tables in-range, semantic names remain unresolved.

## Risks / Notable Concerns
- Boundary truncation risk: the chunk ends mid-instruction (`... e8 4c e6 ff ff 48 83`), so tail disassembly/control reasoning is incomplete without chunk `00003`.
- Symbol blindness: no string/symbol metadata in-range, so API-level attribution (UEFI Boot Services vs shim-internal helpers) cannot be proven from this slice alone.
- Heuristic opcode scanning caveat: raw-byte `E8/E9` scanning over machine code can include false positives; counts are directional indicators, not exact CFG ground truth.
- Security review gap: this region likely includes security-sensitive boot logic, but no policy text/cert identifiers are present in this chunk to anchor high-confidence behavioral claims.

## Unresolved Cross-Chunk References
- Required for backward target resolution:
  - `chunk-caaec8a38fb4-00001-of-00004` (contains most high-frequency callee offsets used here, e.g. around `0x36xxx-0x3a1xx`).
- Required for forward target and truncated tail resolution:
  - `chunk-caaec8a38fb4-00003-of-00004` (needed to decode the final partial instruction and validate forward call destinations around `0x821xx-0x822xx`).
- Additional completeness check:
  - `chunk-caaec8a38fb4-00004-of-00004` may contain related post-code metadata/tables referenced indirectly by forward edges.

## Conclusion
Byte range `262144-524288` is an execution-heavy internal code slice of the EFI binary with strong backward dependencies and moderate forward links, no direct text/config artifacts, and a non-terminal boundary (mid-instruction cutoff). Full semantic labeling of called routines requires correlation with adjacent chunk reports.
