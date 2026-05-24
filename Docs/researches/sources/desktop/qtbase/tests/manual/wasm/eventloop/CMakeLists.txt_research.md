# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/CMakeLists.txt

Source group: `group-017343-b9bef7c5d095`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/CMakeLists.txt`

**Purpose**
- Declares the manual WebAssembly event loop test suite structure by including subprojects.

**Important symbols/configuration**
- `add_subdirectory(...)` entries:
  - `asyncify_exec`
  - `eventloop_auto`
  - `suspendresumecontrol_auto`
  - `main_exec`
  - `main_noexec`
  - `thread_exec`
- Conditional inclusion:
  - `if(QT_FEATURE_widgets) add_subdirectory(dialog_exec) endif()`

**Dependencies**
- CMake build system.
- Qt feature flag `QT_FEATURE_widgets` gates widget-based sample (`dialog_exec`).

**Integration role**
- Acts as the local build manifest for `tests/manual/wasm/eventloop`, wiring all example/test targets into the broader Qt test build.

**Risks**
- Feature-gated `dialog_exec` can be silently excluded in non-widgets builds, reducing behavioral coverage.
- Suite composition is decentralized across subdirs; failures or missing subdir configs can fragment test availability.

**Study notes**
- Compare enabled targets against README to detect drift in documented vs actual test set.
- Confirm whether `eventloop_auto`/`suspendresumecontrol_auto` are intended manual/autotest hybrids.

---

### FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/README.md`

**Purpose**
- Documents the intent of this directory: demonstrating `QEventLoop::exec()` behavior on Qt for WebAssembly and patterns for `main()` without `QApplication::exec()`.

**Important symbols/configuration**
- Key APIs/concepts named:
  - `QEventLoop::exec()`
  - `QApplication::exec()`
  - `QDialog::exec()`
  - `QThread::exec()`
- Listed contents:
  - `main_exec`
  - `main_noexec`
  - `dialog_exec`
  - `thread_exec`
  - `eventloop_auto` (noted as manually run autotest)

**Dependencies**
- Qt for WebAssembly runtime model (event loop semantics in WASM context).
- Widgets dependency implied by `dialog_exec` example.

**Integration role**
- Serves as operator-facing guidance for manual exploration/testing of event loop behavior in wasm-specific scenarios.

**Risks**
- Documentation/build mismatch risk: README omits `asyncify_exec` and `suspendresumecontrol_auto` that appear in `CMakeLists.txt`.
- Statement that `exec()` “does not return” is contextual; without nuance it may be overgeneralized by readers.

**Study notes**
- Reconcile README “Contents” with actual subdirectories for maintenance accuracy.
- Useful entry point for understanding wasm event loop control-flow constraints before reading individual example sources.

