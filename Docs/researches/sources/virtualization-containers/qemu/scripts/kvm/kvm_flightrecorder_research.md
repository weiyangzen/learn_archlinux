# Research: sources/virtualization-containers/qemu/scripts/kvm/kvm_flightrecorder

Source group: `group-036629-6a17aa7b15c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/kvm/kvm_flightrecorder`

**Purpose**
- CLI helper to control Linux `ftrace` as a KVM “flight recorder” using in-memory ring buffers.
- Supports `start [buffer_size_kb]`, `stop`, `dump`, and `tail`.

**Important symbols/config**
- `tracing_dir = '/sys/kernel/debug/tracing'`: hard-coded tracefs/debugfs control path.
- `trace_path(...)`: central path builder for trace control files.
- `start_tracing()` / `stop_tracing()`: enable/disable KVM subsystem tracing and global tracing state.
- Optional per-CPU buffer size via `buffer_size_kb` written to `buffer_size_kb`.
- `dump_trace()` reads `trace`; `tail_trace()` streams `trace_pipe`.

**Dependencies**
- Python 3 runtime.
- Linux tracing filesystem mounted at `/sys/kernel/debug/tracing`.
- Root/write permissions to tracing control files.
- KVM tracepoints available under `events/kvm`.

**Integration role**
- Operational/debug utility in QEMU’s KVM scripts area for host-side incident capture and live trace observation.
- Complements VM/runtime debugging workflows without disk logging.

**Risks / caveats**
- Python 3 bug risk: `write_file()` opens in binary mode (`'wb'`) but many callers pass `str` (`'1'`, `'0'`, `str(buffer_size_kb)`), which raises `TypeError` unless encoded.
- Minimal error handling for missing trace files/events or write failures.
- `start` always calls `stop_tracing()` first, which resets tracer/events globally in this trace instance.
- Continuous tracing can impact host performance (already noted in header comments).

**Study notes**
- Verify expected tracefs layout on target kernel (`debugfs` vs `tracefs` mount conventions).
- Check whether this script is expected to run unchanged on modern Python 3 (string/bytes writes are the key compatibility point).
- Useful to compare behavior with direct `echo` operations in tracefs to validate intended state transitions.

## `sources/virtualization-containers/qemu/scripts/kvm/vmxcap`

**Purpose**
- Host capability inspection tool that reads Intel VMX MSRs and prints decoded support/constraint status for VMX controls and related features (EPT/VPID/VMFUNC, etc.).

**Important symbols/config**
- MSR constants: `MSR_IA32_VMX_*` (e.g., `0x480` basic, `0x48B` secondary proc controls, `0x48C` EPT/VPID caps).
- `msr` class: opens `/dev/cpu/0/msr` (fallback `/dev/msr0`) and reads 64-bit MSR values.
- `Control` class: decodes allowed-0/allowed-1 semantics from control MSRs; status output: `no`, `yes`, `forced`, `default`.
- `Allowed1Control`: variant for tertiary/secondary-exit controls where all bits are allowed-1 semantics.
- `Misc` class: decodes bitfields/flags from non-control MSRs.
- `controls` list: ordered decode specification and printable labels.

**Dependencies**
- Python 3 runtime.
- Linux `msr` device access (`msr` kernel module and appropriate device nodes).
- Privileged access to MSR devices.
- Intel VMX-capable CPU/host context for meaningful values.

**Integration role**
- Standalone diagnostic/introspection script for virtualization engineers validating host VMX feature surface relevant to KVM/QEMU behavior and configuration expectations.

**Risks / caveats**
- Broad `except:` blocks can hide root causes (permissions, missing device, short reads).
- No explicit user-facing error messages when MSR access fails; many fields silently fall back to `0`.
- Uses `struct.unpack('Q', ...)` with native endianness; practically fine for x86 hosts but not portable by design.
- Only reads CPU 0 MSRs; heterogeneous CPU feature scenarios are not checked.

**Study notes**
- Control decoding matches Intel VMX “allowed-0/allowed-1” model; useful reference when correlating with SDM tables.
- `true_cap_msr` handling distinguishes legacy vs “true” control reporting where available.
- Output is human-readable but not machine-parseable; if automation is needed, this script would need a structured output mode.

