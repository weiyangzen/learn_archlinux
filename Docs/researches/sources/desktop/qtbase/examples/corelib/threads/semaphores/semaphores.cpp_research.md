# Research: sources/desktop/qtbase/examples/corelib/threads/semaphores/semaphores.cpp

Source group: `group-013485-9014cd168056`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/threads/semaphores/CMakeLists.txt`

**Purpose**
- Defines the CMake build/install/deploy setup for the Qt semaphore threading example executable `semaphores`.

**Important symbols/configuration**
- `cmake_minimum_required(VERSION 3.16)`, `project(semaphores LANGUAGES CXX)`.
- Hard platform guard:
  - `if (ANDROID) message(FATAL_ERROR ...)` blocks Android builds.
- Qt wiring:
  - `find_package(Qt6 REQUIRED COMPONENTS Core)`
  - `qt_standard_project_setup()`
  - `qt_add_executable(semaphores semaphores.cpp)`
  - `target_link_libraries(semaphores PRIVATE Qt6::Core)`
- Install/deploy:
  - Installs binary/library artifacts via standard bindir/libdir vars.
  - `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)` generates optional deploy script and installs it.

**Dependencies**
- CMake 3.16+.
- Qt6 Core module and Qt CMake API (`qt_*` helper functions).

**Integration role**
- Primary Qt6/CMake build path for this example in the `qtbase/examples/corelib/threads/semaphores` subtree.
- Coexists with qmake project file (`semaphores.pro`) for legacy/alternative build systems.

**Risks**
- Android explicitly unsupported.
- `NO_UNSUPPORTED_PLATFORM_ERROR` may hide deploy-script limitations on some targets (build succeeds, deploy behavior may vary).

**Study notes**
- Good minimal reference for Qt6 example packaging: executable + Core linkage + deploy script generation.

---

## FILE: `sources/desktop/qtbase/examples/corelib/threads/semaphores/semaphores.cpp`

**Purpose**
- Demonstrates classic producer/consumer synchronization using `QSemaphore` over a fixed-size ring buffer.

**Important symbols/configuration**
- Constants and shared state:
  - `DataSize = 100000` total items.
  - `BufferSize = 8192` ring capacity.
  - `char buffer[BufferSize]`.
  - `QSemaphore freeBytes(BufferSize)` initialized with full capacity.
  - `QSemaphore usedBytes` initialized to 0.
- `Producer : QThread::run()`:
  - Repeats `DataSize` times.
  - `freeBytes.acquire()` before writing.
  - Writes random DNA-like char from `"ACGT"` using `QRandomGenerator::global()->bounded(4)`.
  - `usedBytes.release()` after write.
- `Consumer : QThread::run()`:
  - Repeats `DataSize` times.
  - `usedBytes.acquire()` before reading.
  - Prints byte to `stderr` with `fprintf`.
  - `freeBytes.release()` after read.
- `main()`:
  - Creates `QCoreApplication`.
  - Starts both threads and `wait()`s for completion.

**Dependencies**
- Qt Core (`QCoreApplication`, `QThread`, `QSemaphore`, `QRandomGenerator`).
- C stdio/stdlib headers (stdio used directly; stdlib not materially used here).

**Integration role**
- Core pedagogical source file for the example target declared by both CMake and qmake project files.
- Shows semaphore-based bounded-buffer flow control without mutex/condition-variable boilerplate.

**Risks**
- Global shared state is intentional for demo but not ideal architecture for larger systems.
- `fprintf(stderr, "%c", ...)` per byte is slow and can dominate runtime, masking threading characteristics.
- Correctness depends on one producer/one consumer with matching loop counts; changing counts/participants needs protocol updates.
- Uses subclassed `QThread`; in production Qt, worker-object patterns are often preferred for maintainability.

**Study notes**
- Key invariant: `freeBytes + usedBytes == BufferSize` (conceptually), enforcing bounded buffer safety.
- Semaphore ordering (`acquire` before access, matching `release` after access) is the central pattern to retain.

---

## FILE: `sources/desktop/qtbase/examples/corelib/threads/semaphores/semaphores.pro`

**Purpose**
- qmake project definition for the same semaphore example, providing a legacy/alternative build path.

**Important symbols/configuration**
- `SOURCES += semaphores.cpp`
- `QT = core`
- `CONFIG += cmdline` (non-GUI command-line app).
- Install stanza:
  - `target.path = $$[QT_INSTALL_EXAMPLES]/corelib/threads/semaphores`
  - `INSTALLS += target`

**Dependencies**
- qmake toolchain and Qt Core module.

**Integration role**
- Parallel to CMake file; supports environments still using qmake workflows for Qt examples.
- Encodes example installation location under Qt’s examples tree.

**Risks**
- Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if only one is updated.
- Install path relies on Qt installation variables; behavior may differ by packaging setup.

**Study notes**
- Useful for comparing Qt6 CMake-first flow vs legacy qmake declarations for equivalent minimal console example.

