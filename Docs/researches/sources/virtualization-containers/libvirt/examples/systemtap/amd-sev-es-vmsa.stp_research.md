# Research: sources/virtualization-containers/libvirt/examples/systemtap/amd-sev-es-vmsa.stp

Source group: `group-029563-ff620606e3ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/amd-sev-es-vmsa.stp`
- **Purpose:** Captures and hex-dumps a 4 KiB AMD SEV-ES VMSA blob during guest launch (boot vCPU / early vCPU path) for offline analysis.
- **Important symbols/config:** `dump_vmsa(addr)` prints 64-byte rows; probe targets `module("kvm_amd").statement("__sev_launch_update_vmsa@...sev.c:635")`; comments note Linux v6.3 line binding and a Perl command to reconstruct binary.
- **Dependencies:** SystemTap, kernel debuginfo with matching source/line info, `kvm_amd` module internals, SEV-ES-enabled KVM workflow.
- **Integration role:** Kernel-side forensic/debug helper, not general libvirt runtime tracing.
- **Risks:** Extremely kernel-version fragile (line-number probe), exposes sensitive guest CPU state material, and may break silently if struct/layout or code motion changes.
- **Study notes:** Re-anchor probe at the exact point between `clflush_cache_range(...)` and `sev_issue_cmd(...SEV_CMD_LAUNCH_UPDATE...)` for your kernel build before use.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/events.stp`
- **Purpose:** Traces libvirt GLib event-loop operations (add/remove/update/dispatch for handles/timeouts, plus loop iteration signals).
- **Important symbols/config:** `showUpdates`, `showDispatch`, `showIter` toggles; `print_ts()` outputs relative ms timestamps; probes under `libvirt.event_glib.*`.
- **Dependencies:** SystemTap and libvirt tracepoints/tapset exposing `event_glib` probes.
- **Integration role:** Diagnoses event-loop churn, dispatch ordering, and client/server event activity timing.
- **Risks:** High-volume output under load; visibility is tied to GLib event backend probes; PID-only logging can limit thread-level attribution.
- **Study notes:** Use toggles to reduce noise first, then correlate watch/timer IDs across add/update/remove/dispatch lines.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/lock-debug.stp`
- **Purpose:** Tracks `virMutexLock`/`virMutexUnlock` behavior in libvirtd to flag hangs, lock ownership anomalies, and likely deadlock situations.
- **Important symbols/config:** `mx_tolock` (pending lock attempts), `mx_locked` (held locks with backtrace), `filter()` targets only traced process; dynamic library path argument default `"/usr/lib/libvirt.so"`; uses `usymdata($m)` and `sprint_usyms(ubacktrace())`.
- **Dependencies:** SystemTap uprobes, symbolized libvirt/libvirtd binaries, launch pattern `--ldd -d /usr/sbin/libvirtd -c libvirtd`.
- **Integration role:** Runtime lock debugging tool for daemon hangs during development/support triage.
- **Risks:** Overhead from per-lock backtraces, heuristic deadlock detection (contention on same lock vs full wait-cycle graph), no RWLock coverage (explicit TODO), path assumptions may not match distro layout.
- **Study notes:** Review argument preprocessor blocks (`%(...%)`) to understand optional target library injection and startup validation.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/meson.build`
- **Purpose:** Installs SystemTap example scripts as documentation/support artifacts.
- **Important symbols/config:** `install_data([...], install_dir: example_dir / 'systemtap')` with five script filenames.
- **Dependencies:** Meson variable `example_dir` defined by parent build.
- **Integration role:** Packaging hook ensuring examples ship to expected examples directory.
- **Risks:** New scripts must be manually added to this list or they won’t be installed.
- **Study notes:** Keep this list aligned with actual example files to avoid stale/missing install artifacts.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/qemu-monitor.stp`
- **Purpose:** Logs QEMU monitor (QMP) traffic sent/received by libvirt, including async QMP events.
- **Important symbols/config:** `print_ts()` relative timing; probes `libvirt.qemu.monitor_send_msg`, `.monitor_recv_reply`, `.monitor_recv_event`; output includes monitor pointer (`mon`) and optional `fd`; outgoing message trims trailing terminator via `substr(..., strlen(msg)-2)`.
- **Dependencies:** SystemTap plus libvirt qemu-monitor tracepoints.
- **Integration role:** Debugging monitor protocol sequencing, command/reply pairing, and async event interleaving.
- **Risks:** May expose secrets in plaintext (example includes VNC password command), potentially verbose on busy domains, pointer IDs are process-local and not stable identifiers across runs.
- **Study notes:** Use timestamps and `mon` pointer grouping to reconstruct per-monitor request/reply timelines.

### FILE: `sources/virtualization-containers/libvirt/examples/systemtap/rpc-monitor.stp`
- **Purpose:** End-to-end tracing of libvirt RPC message flow on both client and server sides, plus socket lifecycle and FD passing.
- **Important symbols/config:** `verbose` controls raw numeric postfixing in helper name translators; `msginfo(...)` formats `prog/version/proc/type/status/serial`; maps `localAddrs`, `remoteAddrs`, `clientSocks`, `serverSocks` keyed by `pid()`+object.
- **Dependencies:** SystemTap, libvirt RPC tracepoints, and helper mapping functions like `libvirt_rpc_program_name(...)`.
- **Integration role:** Protocol-level observability for API call routing, errors, connection churn, and SCM_RIGHTS FD transfer events.
- **Risks:** Very chatty on active systems; logs network/local endpoint metadata and FD numbers; map correctness depends on matching create/dispose probe events.
- **Study notes:** Start with non-verbose mode for readability, then enable `verbose=1` when numeric protocol fields are needed for deep troubleshooting.

