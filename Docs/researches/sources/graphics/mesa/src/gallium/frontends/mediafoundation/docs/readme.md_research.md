# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/docs/readme.md

Source group: `group-021191-b95114dc2a16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/docs/readme.md`

### Purpose
Project-level README for the DX12 Video Encode Media Foundation Transform (MFT) frontend in Mesa/Gallium. It explains scope (async MFT using DX12 encode via D3D12 pipe backend), source layout, and build configuration for codec variants.

### Important symbols / configuration
- Meson feature flags called out as primary controls:
  - `-Dgallium-mediafoundation=enabled`
  - `-Dvideo-codecs=...`
  - `-Dmediafoundation-codecs=...`
  - `-Dgallium-mediafoundation-test=true` (unit tests)
  - `-Dmediafoundation-store-dll=false` (in example)
- Codec selection patterns:
  - Single codec example: `h264enc`
  - All codecs: `all`
  - HEVC uses `h265enc`; AV1 marked as pending/stub.
- Build profile guidance:
  - Release example with static CRT and many disabled Mesa features.
  - Debug guidance: switch to `-Ddebug=true --buildtype=true` (as written in doc).

### Dependencies and interfaces (as documented)
- Depends on:
  - Media Foundation COM interfaces (`IMFTransform`, `IMFMediaEventGenerator`, `IMFShutdown`, `IMFRealTimeClientEx`, `ICodecAPI`).
  - DX12 video encode path through Gallium D3D12 backend.
- Internal component map identifies major modules:
  - Core encode flow (`encode.cpp`) plus codec-specific paths (`encode_h264.cpp`, `encode_hevc.cpp`, `encode_av1.cpp`).
  - Reference/DPB tracking and capability query utilities.
  - Interop and buffer/device helpers for MF↔pipe and D3D management.
  - Entry points, tracing (WPP), IDL, and tests.
- Mentions related build target location:
  - `src/gallium/targets/mediafoundation` for DLL entry/resources.

### Integration role
Acts as orientation and build contract for this frontend:
- Defines how this MFT is composed from shared + codec-specific code.
- Documents expected Meson switches for integrating codec builds into a Mesa configuration.
- Connects frontend code to target DLL packaging and optional test build.

### Risks / caveats
- AV1 path explicitly “stub only” in encode and reference tracking; functional completeness risk if enabled.
- “Comingle” shared-code model across codecs can increase coupling/regression risk when building `all`.
- Build command is highly Windows/toolchain-specific; portability assumptions are narrow.
- Debug instruction uses `--buildtype=true`, which may be ambiguous relative to common Meson buildtype values; worth verifying in current build scripts/tooling.

### Study notes
- Use this README first to map source files before deep-diving implementation.
- Cross-check listed files against actual directory contents and Meson options for drift.
- Prioritize reading in this order for behavior understanding:
  1. `mftransform.cpp` / `hmft_entrypoints.cpp`
  2. `encode.cpp` + selected codec file
  3. reference tracker + DPB manager
  4. capability/interop utilities
  5. tests and WPP tracing configuration

