# Research: sources/desktop/qtbase/tests/auto/gui/rhi/qshader/tst_qshader.cpp

Source group: `group-016266-f19d3f0538d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/CMakeLists.txt`

- **Purpose**: Defines the `tst_qshader` Qt autotest target for QRhi/QShader behavior, including bundling shader test assets under `data/`.
- **Important symbols/configuration**:
  - Standalone test bootstrap guarded by `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` for out-of-tree test builds.
  - `file(GLOB_RECURSE qshader_resource_files ... "data/*")` to collect testdata inputs.
  - `qt_internal_add_test(tst_qshader ...)` with `Qt::Gui`, `Qt::GuiPrivate`, `TESTDATA`, and `BUILTIN_TESTDATA`.
- **Dependencies**:
  - CMake 3.16+ in standalone mode.
  - Qt internal test macros and private GUI APIs (`Qt::GuiPrivate`).
  - Runtime dependency on serialized shader fixtures in `data/`.
- **Integration role**:
  - Bridges shader fixture files into the test binary/resources so `tst_qshader.cpp` can load `:/data/*.qsb`.
  - Ensures this test runs both in full Qt builds and standalone test environments.
- **Risks**:
  - `GLOB_RECURSE` may silently include unintended files or miss intended ones if directory conventions drift.
  - Reliance on private Qt module linkage can break with internal refactors.
- **Study notes**:
  - `BUILTIN_TESTDATA` indicates test data is embedded/packaged for reliable CI execution.
  - This file is the packaging/build contract; functional assertions live entirely in `tst_qshader.cpp`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/tst_qshader.cpp`

- **Purpose**: Validates `QShader` and `QShaderDescription` serialization, metadata integrity, key ordering, implicit sharing semantics, resource binding maps, and compatibility across multiple QSB format versions (v4–v8).
- **Important symbols/configuration**:
  - Test class `tst_QShader` with focused slots:
    - Core roundtrip/validity: `serializeDeserialize`, `comparison`, `serializeShaderDesc`.
    - Variant/key behavior: `simpleCompileCheckResults`, `genVariants`, `sortedKeys`.
    - Copy-on-write semantics: `shaderDescImplicitSharing`, `bakedShaderImplicitSharing`.
    - Backend/resource mapping: `mslResourceMapping`, `loadV6WithSeparateImagesAndSamplers`.
    - Versioned format coverage: `loadV4`, `loadV7`, `loadV8`.
    - Manual construction path: `manualShaderPackCreation`.
  - Helper: `getShader(const QString&)` loads serialized `.qsb` via `QShader::fromSerialized`.
  - Frequent private API introspection: `QShaderPrivate::get(...)->qsbVersion`, `QShaderDescriptionPrivate::get(...)`.
- **Dependencies**:
  - QtTest (`QTest`, `QVERIFY`, `QCOMPARE`, `QFAIL`), `QFile`, `QBuffer`, `QDataStream`.
  - Private headers: `qshader_p.h`, `qshaderdescription_p.h`.
  - Resource fixtures: multiple `:/data/*.qsb` binaries and expected reflection metadata.
- **Integration role**:
  - Regression safety net for Qt’s shader pack format evolution and reflection contract consumed by QRhi/scenegraph/material pipelines.
  - Confirms cross-backend shader payload availability (SPIR-V, GLSL variants, HLSL, MSL) and native binding translation behavior.
  - Exercises less-common producer path where modules manually compose `QShader` objects (not just loading prebaked packs).
- **Risks**:
  - Heavy dependence on private structures and exact metadata values (names, offsets, binding indices) can create brittle failures during legitimate internal changes.
  - Fixture-driven assertions can become stale when shader compiler/tooling output changes across platforms/toolchain versions.
  - Some tests encode ordering assumptions (sorted builtins/keys) that may fail if comparator behavior or generation order changes.
  - Manual shader pack test mutates internals directly; it validates flexibility but couples to internal representation details.
- **Study notes**:
  - Version checkpoints:
    - **v4**: older `QShaderDescription` stream serialization path.
    - **v5**: variant-rich packs including batchable vertex shader generation.
    - **v6**: separate image/sampler mapping behavior differences across backends.
    - **v7**: tessellation + Metal-specific compute-style vertex variants and extra bindings.
    - **v8**: storage buffer reflection extensions (`runtimeArrayStride`, qualifier flags).
  - Good reference for expected reflection schema fields: in/out vars, uniform/storage blocks, builtins, per-patch flags, native resource maps.
  - `QTEST_MAIN(tst_QShader)` makes this a standard Qt autotest entry point with MOC-generated metaobject integration.

