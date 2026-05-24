# Research: sources/desktop/qtbase/tests/auto/corelib/ipc/ipctestcommon.h

Source group: `group-015246-572523a4dfad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/ipc/CMakeLists.txt`

**Purpose**
- Gates which IPC auto-test subdirectories are built for `qtbase/corelib/ipc` based on platform and enabled Qt features.

**Important symbols / configuration**
- Platform guards: `NOT ANDROID` and `NOT UIKIT`.
- Feature guards:
  - `QT_FEATURE_sharedmemory OR QT_FEATURE_systemsemaphore` -> include `qnativeipckey`.
  - `QT_FEATURE_sharedmemory` -> include `qsharedmemory`.
  - `QT_FEATURE_systemsemaphore` -> include `qsystemsemaphore`.

**Dependencies**
- Relies on Qt CMake feature variables being preconfigured in the parent build.
- Depends on presence of corresponding test subdirectories.

**Integration role**
- Acts as the top-level router for IPC test coverage; ensures only relevant tests compile/run for a given target configuration.

**Risks**
- Mis-set feature flags can silently skip meaningful tests.
- Platform exclusion (`ANDROID`, `UIKIT`) may hide regressions on those targets if alternate validation is absent.

**Study notes**
- Confirm how `QT_FEATURE_*` is generated in this repo’s configure flow to understand when each test path is active.


### `sources/desktop/qtbase/tests/auto/corelib/ipc/REUSE.toml`

**Purpose**
- Declares REUSE licensing metadata for files in this IPC test area.

**Important symbols / configuration**
- `version = 1`.
- One annotation:
  - `path = ["ipctestcommon.h"]`
  - `precedence = "closest"`
  - `SPDX-FileCopyrightText = "Copyright (C) 2022 Intel Corporation"`
  - `SPDX-License-Identifier = "MIT"`

**Dependencies**
- Depends on REUSE tooling interpreting TOML annotations.

**Integration role**
- Provides license compliance metadata specifically for `ipctestcommon.h`.

**Risks**
- If additional files are added without annotations, compliance checks may fail or become ambiguous.
- `precedence = "closest"` means nearby/other REUSE files can affect effective licensing resolution; worth verifying in full tree.

**Study notes**
- Cross-check whether all IPC test files have explicit SPDX headers or rely on higher-level REUSE inheritance.


### `sources/desktop/qtbase/tests/auto/corelib/ipc/ipctestcommon.h`

**Purpose**
- Shared test helper utilities for IPC-related Qt auto tests, focused on `QNativeIpcKey` type coverage and readable test diagnostics.

**Important symbols / configuration**
- Namespace `IpcTestCommon`:
  - `static QList<QNativeIpcKey::Type> supportedKeyTypes;`
  - `template <typename IpcClass> void addGlobalTestRows()`
    - Logs default/legacy key types.
    - On selected OSes (`FREEBSD`, `DARWIN`, `WIN`, desktop `LINUX` excluding `ANDROID`/`OHOS`), asserts support for default and legacy types.
    - Adds test data column `keyType`.
    - Adds rows conditionally for:
      - `Windows`
      - `PosixRealtime`
      - `SystemV` (`"SystemV-Q"`)
      - `Type('T')` (`"SystemV-T"`) except on `OHOS`.
    - `QSKIP` if no supported types reported.
  - `QNativeIpcKey::Type nextKeyType(...)` rotates through `supportedKeyTypes`.
- `QTest` `toString` specializations:
  - For `QNativeIpcKey::Type`, including fallback numeric rendering.
  - For `QNativeIpcKey`, formats as `QNativeIpcKey(<nativeKey>, <type>)`.

**Dependencies**
- Qt Test and Core APIs: `QTest`, `QNativeIpcKey`, `qDebug`, `QSKIP`, `QVERIFY`.
- C/C++ stdlib: `cstdio`, `memory` (`std::unique_ptr`), `std::snprintf`.

**Integration role**
- Centralizes data-driven key-type enumeration and type/key pretty-printing so multiple IPC test suites can share consistent setup and output.

**Risks**
- `supportedKeyTypes` is static mutable state; if reused across test functions without reset, row/state leakage is possible.
- `nextKeyType` asserts presence in list; misuse before initialization or with unknown type will assert.
- Conditional OS logic can diverge from backend reality over time (notably special-casing `OHOS`, Android comments).

**Study notes**
- Track where `addGlobalTestRows<IpcClass>()` is called to verify lifecycle and state expectations.
- Confirm semantics of `QNativeIpcKey::Type('T')` in current Qt IPC backend code (`qtipccommon_p.h` is referenced by TODO).

