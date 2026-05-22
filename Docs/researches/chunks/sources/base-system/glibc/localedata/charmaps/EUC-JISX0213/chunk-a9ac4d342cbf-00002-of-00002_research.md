# Chunk Research: EUC-JISX0213 (chunk-a9ac4d342cbf-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JISX0213`
- Byte range analyzed: `262144-381714` (length `119570` bytes)
- Approximate source line span: `7631-11442`
- Slice starts mid-line: `True`
- Slice ends mid-line: `False`

## Visible APIs / Config / Data
- Data format is glibc charmap mapping entries of form `<UXXXX> /x..[/x..] ...` (Unicode code point to encoded byte sequence).
- Mapping entries visible in this chunk: `3786`.
- Unicode range covered by visible mappings: `U+3B22` to `U+FA6A`.
- Byte-sequence length distribution: `{2: 3786}` (keys are bytes per encoded character).
- Leading-byte distribution (top 12): `[('0xD7', 94), ('0xD8', 94), ('0xD9', 94), ('0xDA', 94), ('0xDB', 94), ('0xDC', 94), ('0xDD', 94), ('0xDE', 94), ('0xDF', 94), ('0xE0', 94), ('0xE1', 94), ('0xE2', 94)]`.
- Entries starting with `/x8F` (EUC-JISX0213 3-byte extension lead): `0`.
- Entries starting with `/x8E` (single-shift lead region): `0`.
- Entries starting with `/xA1`-`/xFE` (GL area two-byte lead): `3786`.
- `END CHARMAP` appears at chunk-relative line(s): `[3806]`.

## Control Flow / Structure
- This file section is predominantly declarative data; there is no executable control flow.
- Effective parser flow for consumers (`localedef`/charmap readers):
  1. Read mapping rows until `END CHARMAP` marker.
  2. Interpret any subsequent sections/directives that follow that marker (if present).
- Non-empty lines detected after `END CHARMAP`: `4`; this indicates additional metadata/sections are present in this chunk tail.

## Dependencies
- Depends on glibc charmap grammar and tooling that parses this format (notably `localedef`).
- Semantically depends on EUC-JISX0213 encoding rules (lead-byte classes, multi-byte mapping conventions).
- Upstream/downstream locale generation depends on this table correctness for Unicode-to-encoded conversions.

## Risks and Observations
- High density of hand-maintained mapping rows implies risk of transcription errors (wrong Unicode target or wrong byte tuple).
- This slice contains only 2-byte mapping rows; full-file handling may still require variable-length support in parsers if other chunks include additional planes/shifts.
- If duplicate encoded byte sequences map to different Unicode points (or vice versa), conversion ambiguity can occur; this chunk was not globally deduplicated across full file.
- Chunk boundary cuts through logical lines, so standalone chunk review cannot fully validate first/last visible records without adjacent bytes.
- Any trailing directives after `END CHARMAP` must be interpreted in full-file context to ensure no section truncation at file end.

## Unresolved Cross-Chunk References
- Because the slice starts at a non-line boundary, the very first visible record may be a continuation of a mapping line started in chunk 1.
- Global integrity checks require chunk 1:
  - uniqueness of Unicode code points across the entire mapping table,
  - uniqueness/conflict checks for encoded byte tuples,
  - confirmation of section headers that began before this slice.
- If post-`END CHARMAP` metadata is present, earlier chunk context may define related directives or comments explaining expected tail sections.

## Evidence Samples (Chunk-Relative)
### Head (first 12 lines as visible)
```text
0001:    /xd6/xd2     <CJK>
0002: <U5D9D>     /xd6/xd3     <CJK>
0003: <U5DAC>     /xd6/xd4     <CJK>
0004: <U5DAE>     /xd6/xd5     <CJK>
0005: <U5DBD>     /xd6/xd6     <CJK>
0006: <U5D90>     /xd6/xd7     <CJK>
0007: <U5DB7>     /xd6/xd8     <CJK>
0008: <U5DBC>     /xd6/xd9     <CJK>
0009: <U5DC9>     /xd6/xda     <CJK>
0010: <U5DCD>     /xd6/xdb     <CJK>
0011: <U5DD3>     /xd6/xdc     <CJK>
0012: <U5DD2>     /xd6/xdd     <CJK>
```

### Tail (last 20 lines as visible)
```text
3792: <U9EC3>     /xfe/xf1     <CJK>
3793: <U9ED1>     /xfe/xf2     <CJK>
3794: <U9F10>     /xfe/xf3     <CJK>
3795: <U9F39>     /xfe/xf4     <CJK>
3796: <U9F57>     /xfe/xf5     <CJK>
3797: <U9F90>     /xfe/xf6     <CJK>
3798: <U9F94>     /xfe/xf7     <CJK>
3799: <U9F97>     /xfe/xf8     <CJK>
3800: <U9FA2>     /xfe/xf9     <CJK>
3801: <U59F8>     /xfe/xfa     <CJK>
3802: <U5C5B>     /xfe/xfb     <CJK>
3803: <U5E77>     /xfe/xfc     <CJK>
3804: <U7626>     /xfe/xfd     <CJK>
3805: <U7E6B>     /xfe/xfe     <CJK>
3806: END CHARMAP
3807: 
3808: WIDTH
3809: <U3000>...<U7E6B>         2
3810: <U00020089>...<U0002A6B2> 2
3811: END WIDTH
```

### Sample `/x8F...` mappings
```text
(none visible in this slice)
```

### Sample `/x8E...` mappings
```text
(none visible in this slice)
```

## Worker Notes
- This report intentionally covers only the assigned byte range and does not produce a merged per-file report.
