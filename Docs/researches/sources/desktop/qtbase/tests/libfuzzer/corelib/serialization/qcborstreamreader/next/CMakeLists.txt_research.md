# Research: sources/desktop/qtbase/tests/libfuzzer/corelib/serialization/qcborstreamreader/next/CMakeLists.txt

Source group: `group-017045-c2fe0f07a7f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/libfuzzer/corelib/serialization/qcborstreamreader/next/CMakeLists.txt`

**Purpose**
- Defines a standalone libFuzzer target (`next`) for QtCore `QCborStreamReader::next` behavior testing.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`, `project(next LANGUAGES CXX)`.
- Enables Qt auto-processing: `CMAKE_AUTOMOC`, `CMAKE_AUTORCC`, `CMAKE_AUTOUIC`.
- `find_package(Qt6 REQUIRED COMPONENTS Core)`.
- `qt_add_executable(next main.cpp)`.
- Links `Qt::Core`.
- Fuzzer engine selection:
  - If `LIB_FUZZING_ENGINE` env var is set: link that engine.
  - Else: link `-fsanitize=fuzzer`.

**Dependencies**
- Build-time: CMake 3.16+, Qt6 Core, C++ toolchain compatible with sanitizer/fuzzer linkage.
- Runtime/test role depends on libFuzzer-compatible binary.

**Integration role**
- Part of QtBase libfuzzer test tree under CBOR stream reader serialization.
- Provides portable hook for CI or local fuzz infra where engine may be injected externally.

**Risks**
- Direct `-fsanitize=fuzzer` fallback is compiler/toolchain-specific (primarily clang/libFuzzer workflows).
- Environment-driven linker choice can fail silently at configure/build time if `LIB_FUZZING_ENGINE` is invalid.
- No explicit compile options here; assumes broader project/toolchain config provides needed sanitizer flags consistency.

**Study notes**
- Compare with sibling fuzz targets to verify consistent fuzzer-engine injection pattern.
- Check whether project-level sanitizer flags are harmonized with this target’s linker-only fallback.

---

## `sources/desktop/qtbase/tests/libfuzzer/corelib/serialization/qcborstreamreader/next/main.cpp`

**Purpose**
- Implements the libFuzzer entrypoint to stress `QCborStreamReader::next()` over arbitrary byte inputs.

**Important symbols / behavior**
- `extern "C" int LLVMFuzzerTestOneInput(const char *Data, size_t Size)`: required libFuzzer hook.
- Constructs reader with zero-copy input wrapper:  
  `QCborStreamReader reader(QByteArray::fromRawData(Data, Size));`
- Core loop:
  - `while (reader.isValid())`
  - `reader.next(1024);`
- Always returns `0` (standard for fuzz harnesses).

**Dependencies**
- Qt types: `QByteArray`, `QCborStreamReader`.
- Fuzzer runtime provided by build/link configuration from CMake target.

**Integration role**
- Minimal harness focused on parser state transitions and token advancement via `next(maxRecursion)`.
- Intended to expose crashes/hangs/assertions from malformed or adversarial CBOR-like input streams.

**Risks**
- Potential infinite-loop risk if `isValid()` remains true while `next(1024)` does not advance state for certain inputs (worth confirming against reader contract).
- Uses `fromRawData`, so input memory is non-owning; safe only within function lifetime (which is currently respected).
- Fixed recursion/depth argument (`1024`) may mask behaviors at lower limits or extreme nesting policies.

**Study notes**
- Verify `QCborStreamReader::next(int)` semantics on invalid/truncated data and non-advancing states.
- Consider adding progress guard metrics if hang detection becomes an issue in fuzz campaigns.
- Cross-check whether other harnesses exercise complementary APIs (`toTag`, container traversal, string/byte extraction).

