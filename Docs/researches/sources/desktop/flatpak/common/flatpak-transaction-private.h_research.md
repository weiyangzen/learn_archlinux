# Research: sources/desktop/flatpak/common/flatpak-transaction-private.h

Source group: `group-009661-c87f988015ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/common/flatpak-run.c`

**Purpose**
- Core runtime launcher for Flatpak apps/runtimes: builds Bubblewrap (`FlatpakBwrap`) argv/env/fd state, applies permissions, mounts app/runtime/extensions, configures portals/DBus/seccomp, then `spawn`/`exec`s sandboxed process.
- Acts as the main policy-to-enforcement bridge from metadata/context to concrete namespace and filesystem setup.

**Important symbols and configuration**
- Main entrypoint: `flatpak_run_app(...)`.
- Environment shaping:
  - `default_exports`, `no_ld_so_cache_exports`, `devel_exports`.
  - `flatpak_run_apply_env_*`, `flatpak_run_get_minimal_env()`.
- Permission/context handling:
  - `flatpak_app_compute_permissions()`.
  - `flatpak_run_compute_allowed_{shares,devices,sockets,features}()`.
- Mount/runtime wiring:
  - `flatpak_run_setup_base_argv()`, `flatpak_run_add_environment_args()`, `flatpak_run_add_extension_args()`.
  - Per-instance metadata: `flatpak_run_add_app_info_args()` writing `/.flatpak-info` and instance files.
- Security hardening:
  - `setup_seccomp()` (when `ENABLE_SECCOMP`).
  - User namespace handling and `--disable-userns` path.
  - Parental controls gate: `check_parental_controls()` (when `HAVE_LIBMALCONTENT`).
- Optional feature gates:
  - `HAVE_DCONF` for dconf migration/defaults/locks.
  - `HAVE_LIBMALCONTENT` for policy filtering.
  - `ENABLE_SECCOMP` for syscall/socket filtering.

**Dependencies**
- Heavy GLib/GIO + D-Bus stack.
- Flatpak internal modules: context, deploy, exports, instance management, bubblewrap helpers, runtime/session helper proxies.
- System interfaces: `systemd` user bus, `/proc`, namespaces, seccomp/libseccomp, filesystem/sysfs, device nodes, portal services.

**Integration role**
- Central orchestrator invoked by higher-level CLI/transaction flow to run an app.
- Consumes deploy metadata/overrides/context and emits:
  - sandbox process execution,
  - instance/runtime bookkeeping (`info`, `pid`, `run-environ`, `bwrapinfo.json`),
  - optional portal-forwarded file args and DBus proxy setup.

**Risks / fragile areas**
- Security-sensitive complexity: many conditional branches for namespaces, device access, and portal behavior.
- Runtime variability risk: behavior depends on host services (session helper, portals, systemd user instance, malcontent), so fallback paths are critical.
- Compatibility pressure: seccomp rules are shared/copied by external projects (explicit note in code), increasing change-management risk.
- Subtle race/ordering constraints around `.flatpak-info`, lock files, and instance-id signaling are easy to regress.
- `ld.so.cache` regeneration/caching logic is correctness-sensitive when custom app/runtime fds are used.

**Study notes**
- Read top-down by lifecycle: context merge → mounts/extensions → base argv/seccomp → app info/instance files → env/DBus/portals → final exec.
- Track how `FlatpakRunFlags` alter behavior (sandbox mode, devel, pids sharing, session helper, docs portal, etc.).
- For debugging, focus on generated bwrap argv/env (`flatpak_quote_argv` logging points) and instance dir artifacts.

---

## `sources/desktop/flatpak/common/flatpak-syscalls-private.h`

**Purpose**
- Provides fallback syscall number macros for newer Linux syscalls when libc/kernel headers lack them, with ABI-specific base offsets.

**Important symbols and configuration**
- `FLATPAK_MISSING_SYSCALL_BASE` set per ABI (`MIPS`, `ia64`, `alpha`, `x86_64 ILP32`; default `0`).
- Defines `__NR_*` and matching `__SNR_*` macros for syscalls like:
  - `open_tree`, `move_mount`, `fsopen`, `fsconfig`, `fsmount`, `fspick`,
  - `clone3`, `mount_setattr`, `close_range`, `openat2`,
  - `landlock_*`, `memfd_secret`, etc.
- Comment says “Last updated: Linux 5.14, syscall numbers < 448”.

**Dependencies**
- `#include <sys/syscall.h>`.
- Consumed by seccomp/filtering logic (notably in `flatpak-run.c`) so references compile even on older headers.

**Integration role**
- Compile-time portability shim enabling syscall identifiers used in security policy code to exist across toolchains/platform headers.

**Risks / fragile areas**
- Staleness risk: list capped at Linux 5.14; newer syscalls absent.
- ABI-numbering correctness is critical; bad offsets could misidentify syscalls in filters.
- Interaction with libseccomp mapping can still fail on non-native arches (handled in caller with `-EFAULT` logging paths).

**Study notes**
- Treat as low-level compatibility layer, not behavior logic.
- When updating seccomp policies with new syscalls, this header likely needs synchronized updates.

---

## `sources/desktop/flatpak/common/flatpak-transaction-private.h`

**Purpose**
- Private transaction-layer declarations shared internally across Flatpak transaction/dir/ref modules.

**Important symbols and configuration**
- Declares:
  - `flatpak_transaction_ensure_remote_state(...)`
  - `flatpak_transaction_operation_get_decomposed(...)`
- Pulls in private types from:
  - `flatpak-ref-utils-private.h`
  - `flatpak-dir-private.h`
  - public-ish `flatpak-transaction.h`.

**Dependencies**
- Internal Flatpak transaction operation types and remote-state/ref decomposition machinery.

**Integration role**
- Header-level glue between transaction orchestration and decomposed ref/remote state resolution.
- Exposes non-public helpers required by sibling internal compilation units.

**Risks / fragile areas**
- Private API coupling: signature changes can ripple across multiple internal files.
- Include-order/type visibility can break builds if related private headers evolve.

**Study notes**
- Minimal file; real behavior lives in corresponding `.c` implementations.
- Use as a map of internal transaction extension points rather than a logic source.

