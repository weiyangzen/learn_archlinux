# Research: sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-example/Makefile

Source group: `group-029446-69a64bc00025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-example/Makefile`

**Purpose**
- Builds a shared-object plugin (`full.so`) from `full.c` for crun seccomp-notify plugin loading.

**Important symbols/config**
- Target: `full.so: full.c`
- Compile/link flags:
  - `-fPIC` for position-independent code (required for shared libs).
  - `-shared` to emit `.so`.
  - `-lpthread` because the plugin handles requests with threads.
- Uses `$(CC)` from environment/toolchain.

**Dependencies**
- C compiler with shared-library support.
- POSIX threads library at link time.

**Integration role**
- Produces the runtime artifact crun can load as a seccomp notify plugin example.

**Risks**
- No hardening/warning flags in this minimal example (debuggability/safety tradeoff).
- Assumes pthread and Linux seccomp headers/libraries are available.

**Study notes**
- This file is intentionally minimal; the runtime behavior is entirely in `full.c`.


## `sources/virtualization-containers/crun/contrib/seccomp-notify-plugin-example/full.c`

**Purpose**
- Demonstrates a seccomp-notify plugin that always denies requests with `ENOSPC`, and replies asynchronously by spawning a detached thread per notification.

**Important symbols/config**
- `struct args_s`: per-request context (`id`, `seccomp_fd`, `resp` buffer).
- `start_routine(void *arg)`:
  - Simulates work via `sleep(3)`.
  - Fills `seccomp_notif_resp` (`id`, `error = -ENOSPC`, `flags = 0`).
  - Sends response with `ioctl(SECCOMP_IOCTL_NOTIF_SEND)`.
- `handle_async(...)`:
  - Allocates request state and response buffer sized by `sizes->seccomp_notif_resp`.
  - Creates detached pthread and returns immediately.
- Plugin API exports:
  - `run_oci_seccomp_notify_start(...)`: validates config struct size.
  - `run_oci_seccomp_notify_handle_request(...)`: delegates to async handler and sets `*handled = RUN_OCI_SECCOMP_NOTIFY_HANDLE_DELAYED_RESPONSE`.
  - `run_oci_seccomp_notify_stop(...)`: no-op.
  - `run_oci_seccomp_notify_plugin_version()`: returns `1`.

**Dependencies**
- Linux seccomp notify ABI (`<linux/seccomp.h>`, `SECCOMP_IOCTL_NOTIF_SEND`).
- crun plugin interface header: `../../src/libcrun/seccomp_notify_plugin.h`.
- pthreads, ioctl/syscall-facing libc APIs.

**Integration role**
- Implements the expected crun seccomp-notify plugin lifecycle and request handler contract.
- Uses delayed-response mode so crun watcher expects out-of-band response completion.

**Risks**
- Thread-per-request model can exhaust resources under load.
- Error paths intentionally leak/abort in edge cases (comment notes leaks on watcher termination path).
- `abort()` on failed `ioctl` is aggressive and can terminate plugin process.
- Minimal input/state validation beyond config struct size check.

**Study notes**
- Good reference for delayed-response semantics and required exported function names/signatures.
- Shows how `seccomp_notif_sizes` drives safe response allocation size.
- Example prioritizes API demonstration over production robustness.

