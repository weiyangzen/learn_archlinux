# Research: sources/virtualization-containers/qemu/tools/i386/qemu-vmsr-helper.c

Source group: `group-037002-d70364f00200`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tools/i386/qemu-vmsr-helper.c`

**Purpose**
- Privileged helper daemon for QEMU to read a small whitelist of Intel RAPL MSRs from host `/dev/cpu/<id>/msr` and return values over a Unix socket.
- Designed to isolate raw MSR access from unprivileged QEMU processes.

**Important symbols / configuration**
- `MSR_PATH_TEMPLATE`: `/dev/cpu/%u/msr`.
- Runtime paths from `compute_default_paths()`:
  - socket: `.../run/qemu-vmsr-helper.sock`
  - pidfile: `.../run/qemu-vmsr-helper.pid`
- State machine: `RUNNING`, `TERMINATE`, `TERMINATING` with signal-driven shutdown.
- Request wire format: `uint32_t request[3]` = `{msr, cpu_id, tid}`.
- Access controls:
  - `is_msr_allowed()` whitelist check (RAPL-only).
  - `is_tid_present(peer_pid, tid)` ensures requested TID exists under peer PID.
- Environment checks:
  - `is_intel_processor()` via CPUID vendor string.
  - `is_rapl_enabled()` via `/sys/class/powercap/intel-rapl/enabled`.
- CLI options: socket path, pidfile, daemon mode, trace, verbose, version/help; optional `-u/-g` parsing behind `CONFIG_LIBCAP_NG`.

**Dependencies**
- QEMU core/runtime: main loop, tracing, logging, module init, PID file, socket activation support.
- QIO channel/socket APIs and coroutine execution model.
- Linux-specific interfaces: `/dev/cpu/*/msr`, `/proc/<pid>/task/<tid>`, sysfs powercap.
- Optional `libcap-ng` for capability handling.

**Integration role**
- Runs as a sidecar service for QEMU i386 virtualization paths that need host RAPL MSR reads.
- Supports direct bind or systemd socket activation (`LISTEN_FDS` path).
- Serves one socket endpoint and processes client requests in per-connection coroutines.

**Risks / caveats**
- `-u/-g` are parsed but no visible UID/GID switch is applied in this file; privilege-drop behavior appears limited to capability set manipulation.
- TID existence check is TOCTOU-sensitive (thread may exit/recycle after check).
- No protocol versioning/endianness negotiation in request struct.
- `cpu_id` is not range-validated; relies on open/read failure handling.
- `num_active_sockets` tracks server socket only; shutdown can terminate while client coroutines may still be active.
- Intel/vendor and RAPL sysfs checks hard-fail startup; portability intentionally narrow.

**Study notes**
- Trace full request lifecycle: `accept_client()` -> `vh_co_entry()` -> read/validate -> `vmsr_read_msr()` -> reply.
- Compare with QEMU caller side to confirm exact request packing/order.
- Verify expected privilege model in surrounding build/systemd units (especially with `CONFIG_LIBCAP_NG`).

---

### `sources/virtualization-containers/qemu/tools/i386/rapl-msr-index.h`

**Purpose**
- Defines the allowed MSR constants used by the helper’s whitelist logic.

**Important symbols / configuration**
- `MSR_RAPL_POWER_UNIT` `0x00000606`
- `MSR_PKG_POWER_LIMIT` `0x00000610`
- `MSR_PKG_ENERGY_STATUS` `0x00000611`
- `MSR_PKG_POWER_INFO` `0x00000614`
- Comment requires sync with `target/i386/cpu.h`.

**Dependencies**
- Included by `qemu-vmsr-helper.c` for enforcement in `is_msr_allowed()`.

**Integration role**
- Security boundary artifact: constrains helper to a minimal RAPL MSR subset rather than arbitrary MSR reads.

**Risks / caveats**
- Drift risk if `target/i386/cpu.h` changes and this list is not updated.
- Missing MSRs can break expected telemetry; extra MSRs increase attack surface.

**Study notes**
- Treat this header as policy, not just constants.
- Add/change entries only with explicit security and compatibility review.

