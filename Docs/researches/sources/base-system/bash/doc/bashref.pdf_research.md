# Research: sources/base-system/bash/doc/bashref.pdf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bashref.pdf`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.pdf/chunk-3ed549a3519f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.pdf/chunk-3ed549a3519f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.pdf/chunk-3ed549a3519f-00003-of-00004_research.md` |
| 4 | 786432-855783 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.pdf/chunk-3ed549a3519f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3ed549a3519f-00001-of-00004`

# Chunk Research Report

- Worker slot: 80
- Chunk id: `chunk-3ed549a3519f-00001-of-00004`
- Source: `sources/base-system/bash/doc/bashref.pdf`
- Byte range: `0-262144`
- Scope note: findings below are limited to content visible in this byte slice only.

## 1) What this chunk contains

This chunk is the beginning of a PDF file and includes:

- PDF header: `%PDF-1.5`
- 103 complete `obj ... endobj` objects and 1 started-but-incomplete object (`1431 0 obj`)
- compressed streams using `/Filter /FlateDecode`
- multiple compressed object streams (`/Type /ObjStm`) containing packed PDF objects
- page content streams for title/TOC and early manual chapters
- internal navigation artifacts (`/Annot`, `/Subtype /Link`, `/A << /S /GoTo /D (...) >>`)

Not present in this chunk:

- `xref`, `trailer`, `startxref`, `%%EOF`
- complete document closure/root traversal data

## 2) Visible APIs / config / data

## 2.1 Visible "API" surface from manual content (Bash language/user interface topics)

From recovered page text and object-stream labels, visible topics include:

- Bash introduction/definitions/basic shell features
- quoting (including ANSI-C style quoting references)
- command grammar elements: simple commands, pipelines, lists
- compound commands: looping constructs, conditional constructs, grouping commands, case-like control blocks
- shell expansions and subtopics:
  - brace expansion
  - tilde expansion
  - shell parameter expansion
  - arithmetic expansion
  - filename expansion
  - simple command expansion
  - quote removal
- function semantics and local variable behavior (`local`, `localvar_unset` mentioned)
- positional parameter expansion (`$*` explicitly visible)
- arrays (cross-reference to arrays section visible)
- redirections (TOC entry visible)
- Bash builtins / Bash variables sections
- history facilities and history expansion sections
- interactive shell behavior and startup files
- POSIX-related sections (`Bash POSIX Mode`, `Bash and POSIX`)
- installation/invocation sections

These are documentation topics, not callable code APIs in this repository.

## 2.2 Visible PDF config/data structures

Observed dictionary keys and structures include:

- stream dictionaries with `/Length` and `/Filter /FlateDecode`
- object streams: `/Type /ObjStm`, `/N`, `/First`
- page-related packed objects (inside object stream payload), e.g.:
  - `/Type /Page`
  - `/Contents ... R`
  - `/Resources ... R`
  - `/MediaBox [0 0 612 792]`
  - `/Parent ... R`
- link annotations:
  - `/Type /Annot`
  - `/Subtype /Link`
  - `/Border [0 0 0]`
  - `/Rect [...]`
  - action: `/A << /S /GoTo /D (...) >>`
- destination arrays (from packed objects): `/D [ ... /XYZ ... ]`
- font resource mappings appear in packed data (e.g. `/Font << /F55 ... /F76 ... >>`)

## 2.3 Human-readable data recovered

- Title page strings: "Bash Reference Manual", "Edition 5.3"
- TOC pages with chapter/section labels and page numbers
- early chapter pages (visible page counters around i-iv and 1-24 in extracted streams)
- many section cross-references in the text (e.g., references to sections 3.x/4.x/6.x and page numbers)

## 3) Control flow visible in this chunk

Control flow appears in two layers:

1. PDF rendering/navigation flow:
- page content streams emit text via PDF text operators (`BT`, `ET`, `Tf`, `Td`, `TJ`)
- internal link annotations point to named destinations (`/GoTo /D (...)`)
- object streams pack many logical objects requiring unpacking before full graph traversal

2. Bash language control-flow topics described by the manual text:
- conditionals (`if`/`elif`/`else` style fragments visible)
- case dispatch operators (`;;` visible in discussion)
- loops and grouping constructs
- pipelines/lists with synchronous/asynchronous execution discussion references

Because this is documentation, these are described semantics, not runtime execution in repo code.

## 4) Dependencies visible from this chunk

- PDF dependency: consumers must support PDF 1.5 features, especially object streams (`/ObjStm`) and Flate compression.
- Document production toolchain hints: TeX-related CMap names appear (`TeX-OT1-0`, `TeX-OT1IT-0`, `TeX-OT1TT-0`).
- Bash documentation ecosystem references visible in text:
  - POSIX alignment/mode topics
  - ANSI C quoting context
  - gettext/localization workflow mention
  - GNU Parallel mentioned in navigation labels

## 5) Risks and limitations in this chunk

- Partial-file risk: no xref/trailer/EOF in this range, so full object graph integrity cannot be confirmed here.
- Boundary truncation: object `1431 0 obj` starts near the slice end and is incomplete in this chunk.
- Extraction quality risk: text from PDF content streams includes kerning/control artifacts (e.g., escaped octal/text breaks), so exact prose reconstruction may be imperfect.
- Packed-object risk: many logical objects are embedded in `/ObjStm`; naive parsers that ignore object streams would miss critical structure.
- Semantic completeness risk: many section references point to later pages/sections not fully available in this chunk.

## 6) Unresolved cross-chunk references

The following are visible references that require later chunks for full resolution:

- PDF structural closure and navigation roots:
  - missing `xref`/`trailer`/`startxref`/`%%EOF`
  - unresolved final catalog/pages tree verification
- Incomplete object at boundary:
  - `1431 0 obj` stream content is truncated in this chunk
- Manual section cross-references to later content, including but not limited to:
  - `3.5 Shell Expansions`
  - `3.5.8.1 Pattern Matching`
  - `3.7.3 Command Execution Environment`
  - `4.2 Bash Builtins`
  - `4.3.2 The Shopt Builtin`
  - `6.4 Bash Conditional Expressions`
  - `6.7 Arrays`
  - `6.11 Bash and POSIX`
  - `10 Installing Bash`

## 7) Concrete evidence snapshot

Representative objects recovered and decoded from this chunk:

- CMap resources: objects `1`, `2`, `3`
- title/intro and TOC content streams: objects `6`, `14`, `62`, `134`, `207`, `252`
- object streams with navigation labels and packed objects: `10`, `212`, `351`, `542`, `741`, `881`, `982`, `1084`, `1184`, `1286`
- early chapter content streams (introduction through basic features pages): e.g., `831`, `836`, `841`, `859`, `872`, `879`, ... `1422`
- boundary-truncated object: `1431`

### Chunk 2: `chunk-3ed549a3519f-00002-of-00004`

# Chunk Research: `sources/base-system/bash/doc/bashref.pdf` (chunk `chunk-3ed549a3519f-00002-of-00004`)

## Scope
- Source path: `sources/base-system/bash/doc/bashref.pdf`
- Byte range analyzed: `262144-524288`
- Chunk size: `262,144` bytes
- Analysis constraint: only this chunk/range was inspected.

## High-Level Findings
- This chunk is a dense PDF-internal data region, not directly human-readable Bash reference text.
- The visible content is dominated by compressed stream objects (`stream ... endstream`) with `/Filter /FlateDecode`.
- `100` stream objects are visible in this range, with object IDs spanning `1400` to `2017`.
- `6` of those are object-stream containers (`/Type /ObjStm`) that themselves embed additional compressed PDF objects.
- This indicates the chunk is primarily structural/packaging data for PDF object storage and rendering resources, not chapter prose.

## Visible APIs / Config / Data

### PDF object and compression contracts
- Repeated PDF object framing is visible:
  - `<id> 0 obj`
  - Dictionary (`<< ... >>`)
  - `stream ... endstream`
  - `endobj`
- Stream compression contract is consistent across all visible stream objects:
  - `/Filter /FlateDecode`
- Stream length metadata is present and varies per object:
  - e.g., `/Length 2463`, `/Length 3212`, `/Length 3118`, `/Length 3668`, `/Length 3560`, etc.

### Object-stream (`ObjStm`) containers (visible)
These are explicit container objects in this chunk:
- `1400 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 994`, `/Length 2550`, `/Filter /FlateDecode`
- `1506 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 982`, `/Length 2439`, `/Filter /FlateDecode`
- `1629 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 974`, `/Length 2301`, `/Filter /FlateDecode`
- `1715 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 960`, `/Length 1895`, `/Filter /FlateDecode`
- `1817 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 961`, `/Length 1871`, `/Filter /FlateDecode`
- `1920 0 obj`: `/Type /ObjStm`, `/N 100`, `/First 964`, `/Length 2217`, `/Filter /FlateDecode`

Interpretation (chunk-local):
- `/N 100` suggests each object stream packs 100 embedded objects.
- `/First <offset>` gives byte offset to first embedded object body within the decoded object-stream payload.

### Other visible stream objects
- Most other objects in this range are untyped stream dictionaries with `/Length` + `/Filter /FlateDecode` only.
- No uncompressed, readable manual text is exposed directly in this byte slice.

## Control Flow (Chunk-Local, Data Processing Perspective)
From this chunk alone, the processing flow implied for a PDF reader is:
1. Parse indirect object boundaries (`<id> 0 obj ... endobj`).
2. Read stream dictionary metadata (`/Length`, `/Filter`, and when present `/Type /ObjStm`, `/N`, `/First`).
3. Inflate stream payloads via Flate (zlib/deflate).
4. For `/Type /ObjStm`, parse packed sub-objects from decompressed bytes using `/N` and `/First`.
5. Use resulting objects later via cross-reference resolution (not fully visible in this chunk).

## Dependencies
- PDF parser supporting indirect objects and stream dictionaries.
- Deflate/zlib decompression for `/FlateDecode`.
- PDF 1.5+ object-stream support (`/Type /ObjStm`, `/N`, `/First`).
- Cross-reference/object resolution logic across byte ranges/chunks (since object references and xref/trailer are not fully self-contained here).

## Risks / Footguns
- Object streams increase parser complexity: incorrect `/First` or `/N` handling can corrupt object extraction.
- Stream-length mismatch or truncated bytes would break decompression and downstream parsing.
- Because nearly all payload is compressed/binary, naive text extraction may incorrectly conclude “no useful content” even though semantic page/content objects are present inside compressed/object-stream data.
- Security posture note (general PDF risk): compressed nested object structures are historically a common area for parser bugs if bounds checks are weak.

## Unresolved Cross-Chunk References
- This chunk does not provide complete document-level closure signals (`xref`, `trailer`, `startxref`, `%%EOF`) in a readable form.
- The semantic Bash manual text, page-tree hierarchy, font/resource dictionaries, and catalog linkage are not directly recoverable from this slice without adjacent chunks and full-object resolution.
- The embedded objects within each `/ObjStm` are only partially inspectable without decoding and mapping against global xref/object usage from other ranges.

## Constraints Compliance
- Researched only byte range `262144-524288` from `sources/base-system/bash/doc/bashref.pdf`.
- Wrote only this chunk output under `Docs/researches/chunks/...`.
- Did **not** create a merged per-file report.

### Chunk 3: `chunk-3ed549a3519f-00003-of-00004`

# Chunk Research: `sources/base-system/bash/doc/bashref.pdf` (chunk `chunk-3ed549a3519f-00003-of-00004`)

## Scope
- Worker slot: `44`
- Source path: `sources/base-system/bash/doc/bashref.pdf`
- Byte range analyzed: `524288-786432`
- Chunk size: `262,144` bytes
- Analysis constraint: only this chunk/range was inspected.

## High-Level Findings
- This chunk is a mid/late PDF segment containing compressed page-content streams, compressed object-stream containers, and embedded font program streams.
- Visible manual content in decoded page streams spans the end of **Chapter 10 (Installing Bash)** and **Appendices A-D**.
- `49` indirect objects are visible in this byte window (IDs from `2012` through `2855`), with `48` complete stream payloads decompressible via Flate.
- `7` visible `/Type /ObjStm` containers are present and each advertises `/N 100`, indicating heavily packed subordinate object storage.
- Multiple large streams (`2832`, `2834`, `2836`, `2838`, `2840`, `2842`, `2844`, `2847`, `2849`, `2851`, `2853`, `2855`) decode to Type 1 font programs (Computer Modern family), not Bash prose.

## Visible APIs / Config / Data

### 1) Bash-visible interface/data content recovered from decoded page streams
Decoded text samples show these user-facing Bash documentation surfaces in this chunk:

- **Build/configuration options** (tail of Chapter 10):
  - `--enable-alias`
  - `--enable-coprocesses`
  - `--enable-debugger`
  - `--enable-job-control`
  - `--enable-multibyte`
  - `--enable-xpg-echo-default`
  - Related option behavior text references `coproc`, job control, and `xpg_echo` default behavior.
- **Appendix A: Reporting Bugs**
  - Guidance to verify a bug against latest Bash and reporting expectations.
- **Appendix B: Major Differences From The Bourne Shell**
  - Differences around expansion behavior, redirections, builtins (`enable`, `test`), timing keyword `time`, and quoting behavior.
- **Appendix C: GNU Free Documentation License**
  - License terms and distribution/modification clauses.
- **Appendix D: Indexes**
  - Index of shell builtins, reserved words, parameters/variables, Readline command names, and topic index entries.

### 2) PDF configuration/data structures visible in this chunk
- Standard stream dictionaries:
  - `/Length <n>`
  - `/Filter /FlateDecode`
- Object-stream containers:
  - `/Type /ObjStm`
  - `/N 100`
  - `/First <offset>`
- Font-program-like streams with three-length metadata:
  - `/Length1`, `/Length2`, `/Length3`, `/Length`, `/Filter /FlateDecode`
  - Decode headers like `%!PS-AdobeFont-1.0: CMR10 003.002`, `CMBX12`, `CMCSC10`, `CMMI10`, `CMMI12`, `CMMI9`, `CMR9`, `CMSL10`, `CMSLTT10`, `CMSY10`, `CMTI10`.

### 3) Key visible object IDs and roles (chunk-local)
- Page/content-like compressed streams: `2032`, `2053`, `2071`, `2081`, `2091`, `2111`, `2138`, `2166`, `2191`, `2211`, `2225`, `2230`, `2235`, `2238`, `2243`, `2247`, `2251`, `2256`, `2260`, `2264`, `2330`, `2357`, `2433`, `2512`, `2620`, `2638`, `2750`, `2762`, `2813`.
- Packed object-stream containers: `2012`, `2117`, `2227`, `2359`, `2514`, `2621`, `2764`.
- Embedded font program streams: `2832`, `2834`, `2836`, `2838`, `2840`, `2842`, `2844`, `2847`, `2849`, `2851`, `2853`, `2855`.

## Control Flow (Chunk-Local)
From this slice, the effective parsing/rendering flow implied by the PDF data is:

1. Parse indirect object boundaries (`<id> 0 obj ... endobj`).
2. Read object dictionary keys (`/Length`, `/Filter`, `/Type /ObjStm`, `/N`, `/First`, `/Length1-3`).
3. Inflate stream payloads via Flate (zlib/deflate).
4. For page-content streams, interpret PDF text operators (`BT`/`ET`, `Tf`, `Td`, `TJ`) to render chapter/appendix text.
5. For `/ObjStm`, unpack embedded object lists using the leading index pairs and `/First` offset.
6. For font streams, load PostScript Type 1 program data used by text rendering (Computer Modern fonts in this chunk).

## Dependencies
- **PDF 1.5 object-stream support**: required due to repeated `/Type /ObjStm` usage.
- **Flate decompression support**: all visible streams use `/Filter /FlateDecode`.
- **PDF text operator interpreter**: needed to reconstruct readable chapter/appendix content from text drawing commands.
- **Type 1/PostScript font handling**: required for embedded Computer Modern font streams.
- **Cross-reference resolution across chunks**: object references and final document graph closure are not complete within this slice alone.

## Risks / Footguns
- **High object-packing density**: `/ObjStm` usage means naive parsers that only read top-level indirect objects can miss many logical objects.
- **Boundary dependence**: this range begins/ends mid-document; validating object reachability and reference integrity requires other chunks.
- **Text extraction noise**: extracted prose contains PDF encoding artifacts (ligature/octal remnants, spacing/kerning breaks), so exact literal wording may be imperfect.
- **Font stream complexity**: large embedded font programs can trigger parser edge cases if length handling is incorrect.
- **Assumption risk on semantic sequence**: chapter/appendix continuity is inferred from local decoded text and page headers only.

## Unresolved Cross-Chunk References
- Full PDF closure artifacts are not established in this chunk alone:
  - `xref`
  - `trailer`
  - `startxref`
  - `%%EOF`
- `/ObjStm` members listed in objects `2012`, `2117`, `2227`, `2359`, `2514`, `2621`, `2764` require global xref/object graph context (outside this chunk) to confirm all referenced object semantics.
- The beginning of Chapter 10 and potentially earlier appendix pages are cross-chunk (prior slice); continuation beyond object `2855` is cross-chunk (next slice).
- Topic index entries in Appendix D reference many sections/pages whose defining content lies outside this byte range.

## Evidence Snapshot (Concise)
- Decoded page-stream headers repeatedly include text draw setup and chapter/appendix labels.
- Sample decoded headings observed:
  - `Chapter 10: Installing Bash`
  - `Appendix A: Reporting Bugs`
  - `Appendix B: Major Differences From The Bourne Shell`
  - `Appendix C: GNU Free Documentation License`
  - `Appendix D: Indexes`
- Sample index data observed:
  - Builtins list includes entries like `alias`, `bg`, `bind`, `break`, `builtin`, `cd`, `command`, `declare`, `echo`, `enable`, `eval`, `exec`, `export`, `history`, `jobs`, `kill`, `test`, `trap`, `type`, `ulimit`, `umask`, `unalias`, `unset`, `wait`.
  - Reserved words list includes `case`, `do`, `done`, `elif`, `else`, `esac`, `fi`, `for`, `function`, `if`, `in`, `select`, `then`, `time`, `until`, `while`.

## Constraints Compliance
- Only byte range `524288-786432` of `sources/base-system/bash/doc/bashref.pdf` was analyzed.
- Output written only to this chunk file under `Docs/researches/chunks/...`.
- No per-file merged report was created.

### Chunk 4: `chunk-3ed549a3519f-00004-of-00004`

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
