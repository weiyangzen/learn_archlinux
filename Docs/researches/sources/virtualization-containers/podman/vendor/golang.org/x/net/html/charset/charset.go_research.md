# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/html/charset/charset.go

Source group: `group-035825-3180183b8a94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/podman/vendor/golang.org/x/net/html/charset/charset.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/golang.org/x/net/html/charset/charset.go)

- **Purpose**
  - Implements HTML-oriented charset handling: label lookup, encoding detection, and reader wrappers that decode input to UTF-8.
  - Follows WHATWG-style behavior for HTML encoding labels and detection order.

- **Important symbols / configuration**
  - `Lookup(label)`: resolves charset label via `htmlindex.Get`, returns wrapped encoding (`htmlEncoding`) plus canonical name.
  - `htmlEncoding.NewEncoder()`: forces non-terminating HTML-safe encoding using `encoding.HTMLEscapeUnsupported(...)`.
  - `DetermineEncoding(content, contentType)`: core detection pipeline on first 1024 bytes:
    1. BOM match (`boms`)
    2. `Content-Type` charset parameter
    3. HTML `<meta>` prescan (`prescan`)
    4. UTF-8 validity heuristic
    5. fallback `windows-1252`
  - `NewReader(r, contentType)`: peeks 1024 bytes, detects encoding, conditionally wraps decoder.
  - `NewReaderLabel(label, input)`: explicit-label decoder helper (useful for XML `CharsetReader`).
  - `prescan(content)`: tokenizer-based scan of `<meta>` tags with pragma rules (`http-equiv=content-type` when needed).
  - `fromMetaElement(s)`: extracts `charset=...` from `content` attribute value.
  - `boms`: UTF-16BE/LE and UTF-8 BOM table.

- **Dependencies**
  - Standard: `bytes`, `fmt`, `io`, `mime`, `strings`, `unicode/utf8`.
  - External:
    - `golang.org/x/net/html` tokenizer for meta scanning.
    - `golang.org/x/text/encoding`, `charmap`, `htmlindex`, `transform` for codec lookup/transform pipeline.

- **Integration role**
  - Sits at text-ingest boundary: normalizes arbitrary HTML byte streams into UTF-8 for downstream parsers.
  - Bridges declared metadata (`Content-Type`, `<meta charset>`) and actual byte patterns (BOM/UTF-8 heuristic).
  - Vendor copy suggests upstream behavior is relied on transitively by Podman’s dependency graph.

- **Risks / edge cases**
  - 1024-byte inspection cap can miss late `<meta charset>`.
  - UTF-8 heuristic may classify high-bit valid data as UTF-8 even when mislabeled legacy bytes are intended.
  - Defaulting to `windows-1252` is spec-aligned but may surprise in non-Western legacy content.
  - In `prescan`, `utf-16*` declarations are normalized to UTF-8 (`encoding.Nop`) per HTML parsing expectations, which may be non-obvious.
  - Duplicate attribute suppression uses exact key bytes; behavior depends on tokenizer’s case normalization assumptions.

- **Study notes**
  - Detection certainty semantics: BOM and `Content-Type` return `certain=true`; meta/heuristic/fallback are `false`.
  - `Lookup` wraps encoders for HTML escaping of unsupported runes, but decoders are plain codec decoders.
  - `NewReader` uses `io.ReadFull` + `io.MultiReader` to preserve stream bytes after preview without data loss.

