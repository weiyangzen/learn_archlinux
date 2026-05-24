## `sources/desktop/qtbase/src/corelib/mimetypes/3rdparty/tika-mimetypes.xml` (chunk 2/2)

### Purpose
Defines MIME detection rules for a large tail section of Apache Tika MIME metadata as vendored/adjusted by Qt.  
This chunk is mostly:
- message/http-like types,
- many `text/*` and programming-language source types,
- `model/*` CAD/3D types,
- broad `video/*` container/codec types,
- final XML-based and text-based format additions.

### Important symbols/configuration in this chunk
- Core rule primitives:
  - `<magic priority="...">` with nested `<match ...>` (offset, type, mask)
  - `<glob pattern="...">` extension/name matching
  - `<sub-class-of type="...">` hierarchy/fallback
  - `<alias type="...">` compatibility names
  - `<root-XML localName=... namespaceURI=...>` XML root detection
- Qt-specific deltas are explicit in comments:
  - `<!-- DISABLED FOR QT: ... -->` around many regex/unicode/complex rules
  - `case-sensitive="true"` for `*.C` and `*.c`
  - re-enabled/conflict-prone globs (e.g., `*.m`, `*.pl`) and Qt-added aliases.
- Detection strategy patterns:
  - Specific signatures first (e.g., `ftyp...`, `RIFF....AVI`, Matroska EBML bytes)
  - generic fallback later (`text/plain`, `video/quicktime` superclass behavior)
  - priority layering to avoid overmatching embedded content (notably HTML/message interplay).

### Dependencies and integration role
- This XML is data-driven config for Qt MIME resolution (from vendored Tika rules), not executable code.
- It integrates with MIME lookup logic that combines:
  - byte signature matching,
  - extension/name globs,
  - XML root inspection,
  - inheritance/alias normalization.
- Downstream behavior affected: file-type detection in Qt apps (open-with, parser routing, content handling).

### Risks / edge cases
- False negatives from Qt-disabled regex/unicode rules (Graphviz, HTML regex hints, Ogg subtype detail, WMV unicode probes).
- False positives/ambiguity from overlapping extensions:
  - `*.m` (Matlab vs Objective-C),
  - `*.pl` (Perl vs Prolog),
  - many source formats subclassed to `text/plain`.
- Priority-sensitive misclassification if future edits change ordering.
- Broad `text/plain` glob list can swallow niche formats when magic is weak.
- Possible maintenance smell: duplicated `\xfe\xff` BOM block in `text/vtt` stanza.

### Study notes
- Read this file as a precedence system, not just a list: `magic` specificity + priority + subclass tree is the real logic.
- For debugging MIME mismatches, inspect in order:
  1. matching magic rules and offsets,
  2. glob collisions,
  3. subclass/alias resolution,
  4. any Qt-disabled upstream Tika rule that would have matched.
- Since this is chunk 2, message-related definitions start mid-context; cross-check chunk 1 for full surrounding hierarchy.
