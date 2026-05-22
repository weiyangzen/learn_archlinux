# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-3ed549a3519f-00004-of-00004`
- Source: `sources/base-system/bash/doc/bashref.pdf`
- Byte range: `786432-855783`
- Slice size: `69,351` bytes
- Scope note: findings below are limited to content visible in this byte slice only.

## 1) What this chunk contains

This slice is the tail region of the PDF and contains document-finalization structures plus several compressed resource objects.

Visible object boundaries in this chunk include:
- `2857 0 obj`
- `2859 0 obj`
- `2861 0 obj`
- `2863 0 obj`
- `2846 0 obj`
- `2873 0 obj`
- `2874 0 obj`
- `2947 0 obj`
- `2948 0 obj`

The slice ends with:
- `startxref`
- numeric offset `848473`
- `%%EOF`

So this chunk includes the physical file ending for `bashref.pdf`.

## 2) Visible APIs / config / data

## 2.1 PDF structural/data contracts

The following PDF dictionary keys and stream contracts are directly visible:
- stream framing: `stream ... endstream`
- object framing: `<n> 0 obj ... endobj`
- compression filter: `/Filter /FlateDecode`
- stream lengths: `/Length ...`

### Object-stream containers (`/Type /ObjStm`)
- `2846 0 obj`
  - `/Type /ObjStm`
  - `/N 100`
  - `/First 972`
  - `/Length 3158`
  - `/Filter /FlateDecode`
- `2873 0 obj`
  - `/Type /ObjStm`
  - `/N 100`
  - `/First 883`
  - `/Length 1849`
  - `/Filter /FlateDecode`
- `2874 0 obj`
  - `/Type /ObjStm`
  - `/N 86`
  - `/First 849`
  - `/Length 3931`
  - `/Filter /FlateDecode`

Decoded heads of these object streams show packed object-number/offset tables, e.g. entries beginning with `2845 0 ...`, `711 0 ...`, and `321 0 ...`.

### Cross-reference stream object
- `2948 0 obj`
  - `/Type /XRef`
  - `/Index [0 2949]`
  - `/Size 2949`
  - `/W [1 3 1]`
  - `/Root 2946 0 R`
  - `/Info 2947 0 R`
  - `/ID [<B774CA8C81C5E5DF892B58F17BBBC431> <B774CA8C81C5E5DF892B58F17BBBC431>]`
  - `/Length 7049`
  - `/Filter /FlateDecode`

This is the key index structure for object lookup and final document linkage.

### Info/metadata object
- `2947 0 obj` (non-stream dictionary)
  - `/Producer (pdfTeX-1.40.26)`
  - `/Creator (TeX)`
  - `/CreationDate (D:20250530085247-04'00')`
  - `/ModDate (D:20250530085247-04'00')`
  - `/Trapped /False`
  - `/PTEX.Fullbanner (This is pdfTeX, Version 3.141592653-2.6-1.40.26 (TeX Live 2024/MacPorts 2024.70613_1) kpathsea version 6.4.0)`

### Embedded font program streams
Objects `2857`, `2859`, `2861`, `2863` have Type1-like length triplets and Flate-compressed payloads:
- `2857`: `/Length1 1478 /Length2 2293 /Length3 0 /Length 3237`
- `2859`: `/Length1 2701 /Length2 17430 /Length3 0 /Length 18977`
- `2861`: `/Length1 721 /Length2 7244 /Length3 0 /Length 7831`
- `2863`: `/Length1 721 /Length2 1308 /Length3 0 /Length 1879`

Inflated stream headers identify embedded fonts:
- `CMTT12`
- `CMTT9`
- `SFRM1095`
- `SFRM1440`

These are rendering dependencies, not Bash runtime APIs.

## 3) Control flow visible in this chunk

Control flow here is PDF loading/finalization flow, not shell execution logic:

1. Parse trailing indirect objects (`2947`, `2948`, etc.).
2. Inflate compressed streams with `/FlateDecode`.
3. For `/Type /ObjStm`, unpack embedded objects using `/N` and `/First`.
4. Parse `/Type /XRef` stream with `/W [1 3 1]` and `/Index [0 2949]` to build object-address map.
5. Follow `/Root 2946 0 R` and `/Info 2947 0 R` pointers for catalog and metadata.
6. Use `startxref 848473` and `%%EOF` as file-termination anchors.

## 4) Dependencies

Visible dependencies implied by this chunk:
- PDF 1.5+ parser features (xref streams and object streams).
- Deflate/zlib decompression support for `/FlateDecode`.
- Type1 font handling (embedded font programs found in 2857/2859/2861/2863).
- TeX/pdfTeX document production toolchain metadata (from `2947 0 obj`).

## 5) Risks and limitations

- Chunk locality limitation: this slice is mostly binary/compressed infrastructure; little human-readable Bash manual prose is exposed here.
- Resolver dependency risk: `/Root 2946 0 R` points outside this chunk; full document graph cannot be verified from this slice alone.
- Object-stream parsing risk: failing to unpack `/ObjStm` objects (`2846`, `2873`, `2874`) will hide many indirect objects.
- XRef-stream parsing risk: incorrect interpretation of `/W [1 3 1]` can corrupt object offset reconstruction.
- Boundary-context risk: some objects/stream starts occur before this byte range and continue into it; interpretation depends on prior bytes.

## 6) Unresolved cross-chunk references

Cross-chunk dependencies visible from this slice:
- `2948 0 obj` references `/Root 2946 0 R` (catalog object not present in this chunk).
- Embedded objects listed in `/ObjStm` tables (from `2846`, `2873`, `2874`) require full decode + broader object graph context to map to semantic sections/pages.
- Font resource usage sites (where `CMTT12`, `CMTT9`, `SFRM1095`, `SFRM1440` are referenced) are outside this isolated slice.
- Prior chunks are needed to fully trace page/content objects that xref entries point to.

## 7) Evidence summary

Concrete tail markers recovered in this byte range:
- `startxref`
- `848473`
- `%%EOF`

Concrete metadata recovered in this byte range:
- producer/creator/date/toolchain in `2947 0 obj`
- cross-reference stream header and root/info pointers in `2948 0 obj`
- multiple compressed embedded font streams and object-stream containers.
