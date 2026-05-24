# Research: sources/base-system/systemd/src/coverage/meson.build

Source group: `group-008625-17ef4bf43ef9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/coverage/coverage.h`

**Purpose**
- Injects gcov-specific runtime hooks to preserve coverage data in paths where normal process-exit instrumentation is skipped or incomplete.

**Important symbols / configuration**
- Declares gcov hooks:
  - `void __gcov_dump(void);`
  - `void __gcov_reset(void);`
- Redefines `_exit` via macro:
  - `_coverage__exit(int)` calls `__gcov_dump()` then real `_exit(status)`.
  - `#define _exit(x) _coverage__exit(x)` ensures call-site interception.
- Wraps missing gcov-covered exec variants:
  - `_coverage_execveat(...)` / `#define execveat(...) ...`
  - `_coverage_execvpe(...)` / `#define execvpe(...) ...`
  - Behavior: `__gcov_dump()` before exec call, `__gcov_reset()` after return (i.e., failure path).

**Dependencies**
- GCC/gcov runtime symbols (`__gcov_dump`, `__gcov_reset`).
- libc/process APIs: `_exit`, `execveat`, `execvpe`.
- Uses `_Noreturn` and macro-based symbol interposition.

**Integration role**
- Intended to be force-included globally (via compiler `-include`) during coverage builds, so all C translation units get these overrides without per-file includes.
- Explicitly excluded for C++ (`#ifndef __cplusplus`) to avoid compatibility issues (noted in file comment).

**Risks / caveats**
- Macro interposition on `_exit`/`exec*` is broad; can surprise code expecting raw symbols.
- Order-sensitive: effectiveness depends on forced include being active in coverage builds.
- C-only guard means C++ units do not get these wrappers (coverage behavior differs there).
- Wrapper semantics for exec rely on gcov style: reset occurs only if exec call returns (typically error).

**Study notes**
- Key design intent: prevent coverage loss on `_exit()` and on exec variants lacking libgcov wrappers.
- This file is infrastructure glue, not feature logic; behavior is build-mode-dependent.

---

## FILE: `sources/base-system/systemd/src/coverage/meson.build`

**Purpose**
- Activates coverage header interposition only when Meson coverage option is enabled.

**Important symbols / configuration**
- Conditional: `if get_option('b_coverage')`
- Build flag injection:
  - `userspace_c_args += ['-include', .../coverage.h]`
- Source registration:
  - `userspace_sources += files('coverage.h')`

**Dependencies**
- Meson option `b_coverage`.
- Build variables `userspace_c_args` and `userspace_sources` defined elsewhere in systemd build scripts.

**Integration role**
- Wiring layer that enforces repository-wide C compilation inclusion of `coverage.h` in coverage mode.
- Ensures no manual per-target/per-file include changes are needed.

**Risks / caveats**
- Scope is tied to `userspace_*` build sets; anything outside that scope may not get coverage wrappers.
- If `b_coverage` is off, none of these runtime protections apply.

**Study notes**
- This file is the switch that makes `coverage.h` effective at scale; without it, header logic is inert.

