# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1388.h` (chunk-f332763c3bac-00004-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1388.h`
- Byte range inspected: `786432-822594`
- Analysis strictly limited to this chunk.

## Integrity and boundaries
- Chunk byte length: `36162`
- Chunk SHA-256: `a42740e17a28cd5c964c6c87f6887db6bb4630f696031da23eb29f222cf48222`
- Decoded line span in full file: approximately `16744-17234`
- Start boundary is mid-token: first visible text begins with `\x76\x95", "\x76\x96", ...` (missing opening quote from prior chunk).
- End boundary reaches true file end and includes `#endif /* _IBM1388_H */`.

## High-level role of this chunk
This slice is the terminal payload of a large C initializer made of two-byte escaped string literals (`"\\xNN\\xNN"`), followed by final closure of the header file. It contains no new declarations; it completes content that started in earlier chunks.

## Visible APIs / declarations / config
No new API surface is introduced in this chunk:
- No `static const ... =` declaration header appears in-slice.
- No new `struct`, macro, or function definitions appear.
- One initializer close is present: `};` (exactly once in this chunk).
- Header guard close is present: `#endif /* _IBM1388_H */`.

Implication: this chunk is the concluding body of a table declared in earlier chunks (consistent with prior chunk context: `__ucs4_to_ibm1388db[][2]`).

## Data characteristics (chunk-local)
- Complete `"\\xNN\\xNN"` entries detected: `2929`
- Explicit zero entries `"\\x00\\x00"`: `768`
- Non-zero entries: `2161`

Observed patterns:
1. Large contiguous monotonic regions dominate the first ~2/3 of the chunk.
- Representative runs:
- `0x7696 -> 0x76fd` (104 entries)
- `0x7741 -> 0x777f` (63 entries), then `0x7781 -> 0x77fd` (125 entries)
- Repeating pattern continues through prefixes `0x78` .. `0x7f` with the same `0x41-0x7f` and `0x81-0xfd` split.
- Brief tail continuation into `0x8041 -> 0x804e`.

2. Sparse/exception-heavy tail region after the contiguous block.
- Long stretches of `"\\x00\\x00"` interleaved with isolated mapped values.
- Small clusters with prefixes such as `0xfc`, `0xce`, `0xf8`, `0xcd`, `0xfb`, and `0x42`/`0x43`/`0x44`/`0x46`.
- Notable dense islands include:
- `0xf8c4 -> 0xf8f0` contiguous segment.
- `0xfc52 -> 0xfc7d` contiguous segment.
- Final non-zero entries at end of file: `"\\x43\\x4a", "\\x42\\x4a", "\\x42\\x5f", "\\x42\\xa1", "\\x42\\x6a", "\\x42\\x5b"`.

3. Prefix distribution (top groups) confirms mixed dense/sparse composition.
- Most common prefix is `0x00` (sentinel/unmapped entries).
- Dense contiguous prefixes `0x77` to `0x7f` each contribute 188 entries in this slice.

## Control flow
- No executable control flow appears in this chunk.
- Runtime behavior remains table-driven by consumer code outside this slice.
- This chunk’s operational significance is structural: it terminates the active mapping initializer (`};`) and closes the include guard.

## Dependencies
- Semantic interpretation depends on declaration context from previous chunks (symbol/type/start of initializer).
- Consumer-side conversion logic (outside this header chunk) must interpret `"\\x00\\x00"` consistently as unmapped/special case.
- Header-level dependency closure is complete here via visible `#endif`.

## Risks and fragility
1. Boundary-fragment risk at chunk start.
- Because the slice begins mid-literal, standalone parsing of this chunk is impossible.

2. Silent mapping corruption risk.
- Data-only table regions are highly sensitive; any byte-level edit changes conversion behavior with little compile-time visibility.

3. Sentinel handling risk.
- High density of `"\\x00\\x00"` requires strict consumer checks; misuse can emit invalid output pairs or hide unmapped conditions.

4. Cross-table alignment risk.
- Dense sequential ranges imply strong coupling with external range-index arithmetic from earlier chunks; off-by-one errors elsewhere would misaddress this tail payload.

## Unresolved cross-chunk references
1. Owning declaration identity is not visible in this chunk.
- Prior chunks indicate this is the continuation/end of `__ucs4_to_ibm1388db[][2]`, but declaration header is out-of-slice.

2. Semantic policy for unmapped entries is not defined here.
- Whether `"\\x00\\x00"` yields substitution vs conversion error is determined by converter logic outside this chunk.

3. Indexing mechanism is external.
- `struct gap` index tables and lookup routines are defined earlier/outside this range and are required to map UCS4 codepoints into these trailing entries.

## Evidence anchors
- First visible text (line ~16744): `\x76\x95", "\x76\x96", "\x76\x97", ...`
- In-slice closure token count:
- `};` appears `1` time
- `#endif` appears `1` time
- Last visible line: `#endif /* _IBM1388_H */`
