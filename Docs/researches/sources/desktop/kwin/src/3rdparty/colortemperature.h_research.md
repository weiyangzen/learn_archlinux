# Research: sources/desktop/kwin/src/3rdparty/colortemperature.h

Source group: `group-011238-ae5f909b1f55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/3rdparty/colortemperature.h`

- **Purpose**: Provides a lookup-table-based blackbody whitepoint model and a sampler function for color temperature adjustment in KWin.
- **Important symbols/configuration**:
  - `s_blackbodyColor`: `std::array` of `QVector3D` RGB triples at 100K steps from `1000K` to `25000K` (table comments cite Redshift source background).
  - `sampleColorTemperature(int temperature)`: Interpolates between adjacent table entries for `<6500K`; returns pure white for `>=6500K`.
  - `TransferFunction(TransferFunction::gamma22, 0, 1).encodedToNits(...)`: Converts gamma-encoded table values to linear/light-domain values.
- **Dependencies**:
  - Qt type: `QVector3D`.
  - STL: `std::array`.
  - KWin color infrastructure: `core/colorspace.h` (`TransferFunction`).
- **Integration role**: Acts as a small 3rd-party color primitive likely consumed by night-color / warm-screen logic, translating Kelvin-like inputs into linear RGB multipliers.
- **Risks / edge cases**:
  - No lower-bound guard in `sampleColorTemperature`; values `<1000` can produce negative index math.
  - Hard clamp to white for `>=6500K` ignores cooler/daylight temperatures despite table containing >6500K values (explicit TODO).
  - Assumes 100K step interpolation and gamma-2.2 source semantics remain valid for caller expectations.
- **Study notes**:
  - The table is intentionally perceptual/gamma-encoded data, then linearized before use.
  - This file is computationally simple and deterministic; correctness risk is mostly bounds handling and policy choice (6500K clamp), not algorithm complexity.

## `sources/desktop/kwin/src/3rdparty/xcursor.c`

- **Purpose**: Embedded minimal libXcursor-style parser/loader for `.xcursor` binary files, selecting best image size and loading all frames for that nominal size.
- **Important symbols/configuration**:
  - Format constants: `XCURSOR_MAGIC`, `XCURSOR_FILE_*`, `XCURSOR_CHUNK_*`, `XCURSOR_IMAGE_TYPE`, `XCURSOR_IMAGE_MAX_SIZE`.
  - Core internal structs: `XcursorFileHeader`, `XcursorFileToc`, `XcursorChunkHeader`.
  - Allocation/lifecycle: `XcursorImageCreate`, `XcursorImageDestroy`, `XcursorImagesCreate`, `XcursorImagesDestroy`.
  - Parsing pipeline:
    - `_XcursorReadUInt` (little-endian 32-bit decode),
    - `_XcursorReadFileHeader`,
    - `_XcursorFindBestSize`,
    - `_XcursorFindImageToc`,
    - `_XcursorReadImage`,
    - public `XcursorXcFileLoadImages`.
- **Dependencies**:
  - C runtime: `malloc/free`, stdint, stdio/stdlib/string, dirent include (not used in shown code path).
  - API contract from `xcursor.h`: abstract `XcursorFile` callbacks (`read/skip/seek`) for I/O backend.
- **Integration role**: Supplies KWin with cursor image decoding without requiring full external libXcursor linkage in this path; caller provides file transport and desired nominal cursor size.
- **Risks / edge cases**:
  - `_XcursorReadFileHeader` computes `skip = head.header - XCURSOR_FILE_HEADER_LEN` as unsigned; malformed `head.header < min` can underflow and request huge skip.
  - `xhot/yhot` check allows equality (`> width/height`), though comment says hotspot must be inside image; equality may be off-by-one permissive.
  - No explicit integer-overflow guard on `width * height * sizeof(XcursorPixel)` allocation math in `XcursorImageCreate`.
  - Only image chunks are used; comment chunks/types are defined but not consumed.
- **Study notes**:
  - Parser includes several sanity checks (magic/version structure consistency, size limits, chunk type/subtype matching).
  - Loader returns only frames matching nearest available size, which is important for understanding cursor scaling behavior.

## `sources/desktop/kwin/src/3rdparty/xcursor.h`

- **Purpose**: Public C interface for the local xcursor loader implementation.
- **Important symbols/configuration**:
  - Basic typedefs: `XcursorBool`, `XcursorUInt`, `XcursorDim`, `XcursorPixel`.
  - Data models:
    - `XcursorImage` (version, nominal size, dimensions, hotspot, frame delay, ARGB pixel pointer).
    - `XcursorImages` (array of frame pointers and count).
  - I/O abstraction: `struct _XcursorFile` with `closure` + callbacks `read`, `skip`, `seek`.
  - API entrypoints: `XcursorXcFileLoadImages(XcursorFile *file, int size)`, `XcursorImagesDestroy(...)`.
- **Dependencies**:
  - `stdint.h`.
  - C/C++ interoperability via `extern "C"`.
- **Integration role**: Defines the seam between KWin-side file access and the embedded parser, enabling custom file backends while keeping parser code backend-agnostic.
- **Risks / edge cases**:
  - Ownership/lifetime conventions are implicit: caller must destroy returned `XcursorImages`.
  - Callback behavior requirements (seekability, exact read lengths) are not documented here; misuse can cause parser failure.
- **Study notes**:
  - Header is intentionally minimal and stable; most behavior is encoded in `xcursor.c`.
  - Good next step when tracing integration is to find where KWin instantiates `XcursorFile` callback closures and maps decoded pixels into platform cursor objects.

