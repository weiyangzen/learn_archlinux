# Research: sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr/chunk-9ad36944142c-00001-of-00002_research.md` |
| 2 | 262144-385303 | `Docs/researches/chunks/sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr/chunk-9ad36944142c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ad36944142c-00001-of-00002`

### CHUNK Notes — `OpenfootageNET_fieldairport-512.hdr` (bytes `0-262144`)
File: [sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr)

- **Purpose**
  - Binary Radiance HDR image asset (likely environment/lighting texture) used by Qt `tests/manual/rhi/shared` content.
  - This chunk is mostly encoded pixel payload; it is not source logic.

- **Important symbols/configuration observed**
  - `#?RADIANCE`
  - `# Made with Adobe Photoshop`
  - `FORMAT=32-bit_rle_rgbe`
  - Resolution/orientation line: `-Y 256 +X 512` (256 rows, 512 columns, top-to-bottom Y, left-to-right X).
  - Remaining bytes are RLE-compressed RGBE scanline data (binary control/value bytes).

- **Dependencies**
  - Depends on a Radiance HDR decoder that supports RGBE + RLE.
  - Any loader/parser in the surrounding manual RHI test path must preserve raw bytes exactly.

- **Integration role (inferred from path)**
  - Test asset for manual RHI rendering scenarios, likely for skybox/IBL/HDR lighting validation.

- **Risks**
  - Binary corruption from text-mode editing, EOL conversion, or wrong transfer mode.
  - Asset provenance/license must be tracked (name suggests external OpenfootageNET source).
  - Large binary in-repo can affect clone/storage and diff review quality.

- **Study notes**
  - Treat as immutable fixture.
  - Validate by checking header + dimensions + successful decode.
  - If visual regressions appear, verify SHA/hash and confirm loader still handles `32-bit_rle_rgbe`.

### Chunk 2: `chunk-9ad36944142c-00002-of-00002`

### CHUNK: `sources/desktop/qtbase/tests/manual/rhi/shared/OpenfootageNET_fieldairport-512.hdr` (bytes 262144–385303 of 385303)

**Purpose**
- This chunk is the tail portion of a binary Radiance HDR environment texture asset (`.hdr`), not source code.
- In this repo, the file is test content for manual Qt RHI float-texture rendering, used to exercise HDR decode + `RGBA32F` texture upload/render paths.

**Important symbols / configuration linked to this asset**
- Resource path used at runtime: `:/OpenfootageNET_fieldairport-512.hdr` in `floattexture.cpp` (line 186).
- Build/resource wiring:
  - `floattexture.qrc` aliases this exact file.
  - `floattexture/CMakeLists.txt` sets `QT_RESOURCE_ALIAS "OpenfootageNET_fieldairport-512.hdr"` and includes it in `qt_internal_add_resource(...)`.
- Decoder/format expectations in consumer:
  - Requires Radiance signature `#?RADIANCE\n`.
  - Accepts `FORMAT=32-bit_rle_rgbe`.
  - Expects resolution line parseable as `-Y %d +X %d`.
  - Converts to `RGBA32F` and uploads via `QRhiTexture::RGBA32F`.

**Dependencies**
- Consumed by `loadHdr(...)` in `floattexture.cpp`.
- Rendering path depends on `QRhiTexture::RGBA32F` support (`isTextureFormatSupported(...)` warning is present, but upload is still attempted).
- Also paired with shared shaders `texture.vert.qsb` / `texture.frag.qsb` in the same manual test.

**Integration role**
- Acts as canonical HDR sample input for `tests/manual/rhi/floattexture`.
- Validates cross-backend RHI behavior for:
  - file I/O from Qt resources,
  - HDR RGBE decode,
  - float texture creation/upload,
  - sampled rendering in fragment stage.

**Risks / caveats**
- Binary asset is opaque in textual chunk form; semantic correctness must be inferred from consumer behavior, not the bytes shown.
- If asset is changed/replaced:
  - Decoder may fail on unsupported header/orientation/encoding.
  - Different dimensions/dynamic range can alter test behavior/perf.
- Licensing/provenance for this specific HDR file is not evident from `shared/REUSE.toml` (that file only annotates `cube.h`), so SPDX coverage may be incomplete for this asset.

**Study notes**
- Treat this as data, not code: review through usage points (`floattexture.cpp`, `.qrc`, `CMakeLists.txt`) rather than byte content.
- For robustness analysis, focus on `loadHdr` limitations (strict format/orientation assumptions, partial validation, no explicit size guardrails before allocation).
