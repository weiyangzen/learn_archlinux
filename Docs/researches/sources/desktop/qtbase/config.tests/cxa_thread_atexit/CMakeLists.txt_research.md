# Research: sources/desktop/qtbase/config.tests/cxa_thread_atexit/CMakeLists.txt

Source group: `group-013377-3427bad29ee6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/config.tests/cxa_thread_atexit/CMakeLists.txt`

**Purpose**
- Defines a tiny CMake probe executable used by Qt’s configure system for the `cxa_thread_atexit` test.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`
- `project(cxa_thread_atexit LANGUAGES C)`
- `add_executable(cxa_thread_atexit main.c)`
- `target_compile_definitions(... TEST_FUNC=${TEST_FUNC})`: injects a function-like symbol name at compile time.

**Dependencies**
- CMake 3.16+
- C compiler toolchain
- `main.c` in same test directory
- External configure logic must provide `TEST_FUNC` value.

**Integration role**
- Acts as a build-time feature probe in QtBase config tests.
- Bridges configure-time symbol selection (`TEST_FUNC`) into a compile/link check.

**Risks**
- If `TEST_FUNC` is unset or malformed, compile/link failure may be ambiguous.
- Probe correctness depends on the caller passing the intended ABI symbol/function.

**Study notes**
- This file is intentionally minimal; most semantics come from the configure framework that sets `TEST_FUNC`.
- Good place to trace from: higher-level Qt configure scripts that invoke this test and interpret success/failure.

---

### `sources/desktop/qtbase/config.tests/cxa_thread_atexit/main.c`

**Purpose**
- Implements the probe body for thread-local destructor registration support via a configurable function symbol (`TEST_FUNC`).

**Important symbols / configuration**
- `typedef void (*dtor_func)(void *);`
- `int TEST_FUNC(dtor_func func, void *obj, void *dso_symbol);`
- `main()` calls `TEST_FUNC(NULL, NULL, NULL)` and returns its result.
- VxWorks guard:
  - `#if defined(__vxworks) || defined(__VXWORKS__)`
  - emits `#error` with rationale about broken TLS destructor timing vs pthread state lifetime.

**Dependencies**
- `<stddef.h>`
- Compile-time macro substitution for `TEST_FUNC`.
- Platform preprocessor macros for VxWorks detection.

**Integration role**
- Verifies that the selected runtime/API entrypoint can be referenced/called with expected signature.
- Explicitly blocks VxWorks in this path due to known destructor/pthread lifecycle incompatibility.

**Risks**
- Signature assumptions for `TEST_FUNC` must match actual target function; mismatch can cause false failures.
- Returning `TEST_FUNC` result directly may encode runtime behavior differences into probe result.
- Hard VxWorks `#error` forces deterministic failure even if toolchain otherwise supports symbol presence.

**Study notes**
- This is a capability-and-safety probe, not production logic.
- The VxWorks comment documents a concrete ordering bug: TLS destructors can run after pthread metadata teardown, making `pthread_self()`-using destructors unsafe.

