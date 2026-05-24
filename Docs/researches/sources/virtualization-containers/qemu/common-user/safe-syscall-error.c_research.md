# Research: sources/virtualization-containers/qemu/common-user/safe-syscall-error.c

Source group: `group-036102-5d26dca21575`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/common-user/meson.build`
- **Purpose**: Gates and wires user-mode-only common sources into the QEMU build.
- **Important symbols/configuration**:
  - `if not have_user ... subdir_done()` skips this subtree unless user-mode emulation is enabled.
  - `common_user_inc += include_directories('host/' / host_arch)` injects host-arch-specific include path.
  - `user_ss.add(files(...))` registers `safe-syscall.S` and `safe-syscall-error.c` in the user-mode source set.
- **Dependencies**:
  - Meson vars: `have_user`, `host_arch`, `common_user_inc`, `user_ss`.
  - Host-specific assembly include layout under `host/<arch>/`.
- **Integration role**: Build-time selector ensuring safe-syscall support is compiled only for user-mode, with host-architecture resolution.
- **Risks**:
  - Wrong `host_arch` mapping breaks inclusion of `safe-syscall.inc.S`.
  - If `have_user` is false unexpectedly, runtime/plugin user-mode pieces are absent.
- **Study notes**: Track where `have_user`/`user_ss` are defined (top-level Meson) to understand full compilation graph.

### `sources/virtualization-containers/qemu/common-user/plugin-api.c.inc`
- **Purpose**: Implements user-mode-specific plugin API helpers exposing binary path and code range metadata.
- **Important symbols/configuration**:
  - `qemu_plugin_path_to_binary()` returns `g_strdup(ts->bprm->filename)`.
  - `qemu_plugin_start_code()`, `qemu_plugin_end_code()`, `qemu_plugin_entry_code()` return fields from `ts->info`.
  - Uses `TaskState *ts = get_task_state(current_cpu)`.
- **Dependencies**:
  - Headers: `qemu/plugin.h`, `accel/tcg/vcpu-state.h`, `qemu/main-loop.h`, `qemu.h`.
  - Runtime globals/helpers: `current_cpu`, `TaskState`, `bprm`, `info`.
  - GLib allocation via `g_strdup`.
- **Integration role**: Bridge from generic plugin API to user-mode process/task metadata, enabling plugins to map instrumented code to executable identity/ranges.
- **Risks**:
  - Returned path is heap-allocated (`g_strdup`): caller ownership/free expectations matter.
  - Assumes `current_cpu` and `TaskState` are valid at call time; null/teardown edge cases could crash.
  - Host/task-structure coupling makes this frontend-specific and brittle across TaskState changes.
- **Study notes**: Verify plugin API contract for memory ownership and call context (thread/vCPU safety).

### `sources/virtualization-containers/qemu/common-user/safe-syscall-error.c`
- **Purpose**: C-side errno setter for safe-syscall assembly error path.
- **Important symbols/configuration**:
  - `long safe_syscall_set_errno_tail(int value)` sets `errno = value` and returns `-1`.
  - Comment states it is tail-called from host arch assembly (`safe-syscall.inc.S`).
- **Dependencies**:
  - `user/safe-syscall.h` declaration contract.
  - Host libc/thread-local `errno` model.
- **Integration role**: Normalizes syscall error handling across host architectures by moving errno address/assignment logic into C.
- **Risks**:
  - ABI mismatch between assembly caller and C function signature/calling convention would corrupt error handling.
  - Incorrect tail-call assumptions could affect stack/unwind/debug behavior.
- **Study notes**: Cross-check all host `safe-syscall.inc.S` fragments call this symbol consistently.

### `sources/virtualization-containers/qemu/common-user/safe-syscall.S`
- **Purpose**: Assembly wrapper that includes host-specific safe-syscall implementation and sets non-exec stack metadata.
- **Important symbols/configuration**:
  - `#include "special-errno.h"` for errno-related asm definitions/macros.
  - `#include "safe-syscall.inc.S"` pulls host-arch fragment via include path.
  - ELF guard emits `.note.GNU-stack` with empty flags to avoid executable stack.
- **Dependencies**:
  - Build include path must point to correct `host/<arch>/safe-syscall.inc.S`.
  - Assembler/toolchain support for ELF section directive.
- **Integration role**: Thin portability shim: architecture-independent entry file that dispatches to host-specific syscall/signal race handling logic.
- **Risks**:
  - Missing/incorrect host include yields build failure or wrong syscall behavior.
  - If `.note.GNU-stack` handling regresses, binary may get unnecessary executable stack (security hardening impact).
- **Study notes**: Inspect one concrete `host/<arch>/safe-syscall.inc.S` to understand signal-vs-syscall race mitigation mechanics end-to-end.

