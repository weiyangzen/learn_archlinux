# Research: sources/desktop/qtbase/src/gui/rhi/qshaderdescription.cpp

Source group: `group-014394-691deab036be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/rhi/qshader.cpp`
- **Purpose:** Implements `QShader`, `QShaderKey`, `QShaderVersion`, and `QShaderCode` behavior, including implicit sharing, equality/hash/debug operators, and binary serialization/deserialization of shader packages (`.qsb` payload).
- **Important symbols/configuration:**
  - `QShader::serialized()` / `QShader::fromSerialized()` define the on-disk/in-memory wire format (compressed `QDataStream`, versioned by qsb version ints).
  - Version gates keyed to `QShaderPrivate::QSB_VERSION_*` control which metadata blocks are written/read.
  - Per-key metadata maps: `bindings`, `combinedImageMap`, `nativeShaderInfoMap`.
  - `QDataStream::Qt_5_10` is pinned for compatibility.
- **Dependencies:** `qshader_p.h` private storage/version constants, `QShaderDescription` stream serialization, `QBuffer`, `QDataStream`, `qCompress/qUncompress`, Qt atomics/shared-data helpers.
- **Integration role:** Core transport object for Qt RHI shader assets across backends (SPIR-V, GLSL, HLSL, MSL, DXBC/DXIL, etc.), typically produced by `qsb`/`QShaderBaker` and consumed by pipeline setup.
- **Risks/study notes:**
  - Deserialization trusts input format version and stream structure; malformed or huge compressed input can still be a robustness concern.
  - Old CBOR/binary-JSON `QShaderDescription` payloads are intentionally no longer loaded.
  - `operator==` for `QShader` compares stage/shaders/bindings but not all metadata maps (`combinedImageMap`, `nativeShaderInfoMap`, description), so “equality” is not full structural equivalence.
  - `qHash(QShader)` hashes only stage + first shader entry, so collisions are expected for larger maps.

## `sources/desktop/qtbase/src/gui/rhi/qshader.h`
- **Purpose:** Public (but compatibility-limited RHI) API declaration for shader package abstractions.
- **Important symbols/configuration:**
  - Enums define cross-API normalization: `Stage`, `Source`, `Variant`, `SerializedFormatVersion`.
  - `QShaderVersion` (`version` + `Flags`, notably `GlslEs`), `QShaderKey` (source/version/variant), `QShaderCode` (code + entry point).
  - Metadata APIs for backend remapping: native resource binding map, separate-to-combined sampler mapping, native shader info.
  - Move support (`since 6.7`) and implicit sharing (`Q_DECLARE_SHARED(QShader)`).
- **Dependencies:** `qtguiglobal.h`, Qt containers/hash, `rhi/qshaderdescription.h`.
- **Integration role:** Main API boundary used by higher-level RHI objects and tooling; header defines what serialized shader assets must expose to runtime.
- **Risks/study notes:** Header explicitly warns about limited source/binary compatibility guarantees across Qt minor releases.

## `sources/desktop/qtbase/src/gui/rhi/qshader_p.h`
- **Purpose:** Private backing store and compatibility constants for `QShader`.
- **Important symbols/configuration:**
  - `QSB_VERSION = 9` and historical `QSB_VERSION_WITHOUT_*` constants encode evolution of serialized format.
  - `qtQsbVersion(SerializedFormatVersion)` maps Qt-target format (`Qt_6_4`, `Qt_6_5`, latest) to concrete qsb stream version.
  - `MslNativeShaderInfoExtraBufferBindings` enumerates Metal-specific injected buffer binding slots.
  - Uses `QMap` (not `QHash`) for deterministic key ordering during iteration/serialization.
- **Dependencies:** Private GUI global header, `rhi/qshader.h`, Qt atomics/maps.
- **Integration role:** Hidden ABI/state used by `qshader.cpp` to implement copy-on-write and stable serialization ordering.
- **Risks/study notes:** Any field/order changes here can affect serialization compatibility and cross-version asset loading behavior.

## `sources/desktop/qtbase/src/gui/rhi/qshaderdescription.cpp`
- **Purpose:** Implements `QShaderDescription` reflection model, JSON export, and versioned binary stream encode/decode.
- **Important symbols/configuration:**
  - `typeTab`, `imageFormatTab`, `builtinTypeTab`, tessellation tables map enum values to stable textual JSON/debug names.
  - `QShaderDescriptionPrivate::writeToStream()` / `loadFromStream()` are the reflection wire-format core.
  - Serialization is version-gated (`WITHOUT_VAR_ARRAYDIMS`, `WITHOUT_NATIVE_SHADER_INFO`, etc.) to keep old qsb compatibility.
  - JSON keys centralized via `JSON_KEY(...)` macros for consistency.
- **Dependencies:** `qshaderdescription_p.h`, `qshader_p.h` for version constants, `QDataStream`, `QJsonObject/Array/Document`, debug stream support.
- **Integration role:** Reflection metadata provider for runtime pipeline/resource layout decisions; embedded inside `QShader`.
- **Risks/study notes:**
  - String mapping tables must stay aligned with enum values; mismatches silently corrupt JSON readability or parsing expectations.
  - Version-conditional fields mean older serialized assets lose newer reflection fidelity (expected by design).
  - No JSON deserializer is provided; JSON is inspection/export only.

## `sources/desktop/qtbase/src/gui/rhi/qshaderdescription.h`
- **Purpose:** Public reflection API for shader interfaces and resource layout metadata.
- **Important symbols/configuration:**
  - Rich enums: `VariableType`, `ImageFormat` (SPIR-V aligned), `BuiltinType` (SpvBuiltIn aligned), tessellation mode/winding/partitioning.
  - Structural records: `InOutVariable`, `BlockVariable`, `UniformBlock`, `PushConstantBlock`, `StorageBlock`, `BuiltinVariable`.
  - Methods expose per-category reflection lists and compute/tessellation execution metadata.
- **Dependencies:** Qt core types/containers, array utilities, Qt flag macros.
- **Integration role:** Contract consumed by shader baking, runtime introspection, and tooling (`qsb -d` style JSON export).
- **Risks/study notes:**
  - “Optional” fields intentionally use sentinel defaults (`-1`/`0`); callers must treat them as “unset.”
  - Push constants are represented but QRhi support is limited (documented caveat).

## `sources/desktop/qtbase/src/gui/rhi/qshaderdescription_p.h`
- **Purpose:** Private storage for `QShaderDescription` with copy-on-write reference counting and serialization helpers.
- **Important symbols/configuration:**
  - Holds all reflection collections plus compute/tessellation metadata state.
  - `makeDoc()`, `writeToStream()`, `loadFromStream()` are the internal serialization hooks used by public API.
- **Dependencies:** `rhi/qshaderdescription.h`, Qt atomics/list/json.
- **Integration role:** Internal mutable state behind the value-type `QShaderDescription`.
- **Risks/study notes:** Private-layout churn is expected; external code should not depend on this header.

## `sources/desktop/qtbase/src/gui/rhi/qt_attribution.json`
- **Purpose:** Third-party attribution metadata for an RHI-related shader asset.
- **Important symbols/configuration:**
  - Entry `rhi-miniengine-d3d12-mipmap` ties `mipmap.hlsl` usage to Microsoft DirectX-Graphics-Samples commit `0aa79b...`.
  - Declares `MIT` license, license file, and usage description for D3D12 mipmap generation.
- **Dependencies:** Qt’s attribution/compliance pipeline that aggregates `qt_attribution.json` files.
- **Integration role:** Legal/compliance documentation rather than runtime logic.
- **Risks/study notes:** Version/hash, license file path, and referenced file list must stay accurate to avoid attribution drift.

## `sources/desktop/qtbase/src/gui/rhi/test.hlsl`
- **Purpose:** Minimal vertex shader source used for testing/reference in the RHI D3D path.
- **Important symbols/configuration:**
  - Input semantics: `TEXCOORD0` position, `TEXCOORD1` color.
  - Output semantics: `SV_Position` + passthrough color.
  - Constant buffer `buf` at `register(b0)` with `row_major float4x4 ubuf_mvp`.
- **Dependencies:** HLSL compiler toolchain (`fxc`/`dxc`) and D3D semantic/register conventions.
- **Integration role:** Likely source counterpart to embedded compiled test shader (`vs_test_p.h`) and reflection validation.
- **Risks/study notes:** Source/compiled blob can diverge if one changes without regenerating the other.

## `sources/desktop/qtbase/src/gui/rhi/vs_test_p.h`
- **Purpose:** Windows-only embedded compiled vertex shader bytecode (`g_testVertexShader`) for tests/internal use.
- **Important symbols/configuration:**
  - Guarded by `#ifdef Q_OS_WIN`.
  - Contains commented disassembly/signature metadata from HLSL Shader Compiler 10.1.
  - Exposes `inline constexpr BYTE g_testVertexShader[]` as static binary payload.
- **Dependencies:** `qt_windows.h`/Windows `BYTE` type; consumer code that creates D3D shader objects from DXBC blob.
- **Integration role:** Removes runtime compile dependency for that test shader path by shipping precompiled bytes.
- **Risks/study notes:**
  - Must be regenerated when `test.hlsl` changes.
  - Compiler-version-specific output may affect reproducibility across toolchains.

