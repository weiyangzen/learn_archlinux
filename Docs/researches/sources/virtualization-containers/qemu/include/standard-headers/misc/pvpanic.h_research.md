# Research: sources/virtualization-containers/qemu/include/standard-headers/misc/pvpanic.h

Source group: `group-036460-43b9fc8b7f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/standard-headers/misc/pvpanic.h`

**Purpose**
- Defines the shared ABI bit flags for `pvpanic` events.
- This is a small exported-style header under QEMU `standard-headers`, intended to stay layout-compatible with Linux-side expectations.

**Important symbols / configuration**
- Include guard: `__PVPANIC_H__`.
- Dependency include: `standard-headers/linux/const.h` (for `_BITUL`).
- Event bit macros:
  - `PVPANIC_PANICKED` = `_BITUL(0)`
  - `PVPANIC_CRASH_LOADED` = `_BITUL(1)`
  - `PVPANIC_SHUTDOWN` = `_BITUL(2)`

**Dependencies**
- Relies on `_BITUL(n)` from Linux-style constant helpers to ensure unsigned-long bit constants with correct type/width behavior.

**Integration role**
- Acts as a contract between components that emit/consume `pvpanic` status bits (typically guest/virtual-device/host tooling boundaries).
- Upstream logic elsewhere can OR/test these flags to signal panic, crash kernel load state, or shutdown intent.

**Risks / maintenance concerns**
- ABI sensitivity: changing bit positions or macro names can break interoperability with existing guest/host code expecting these exact values.
- Potential portability assumptions if downstream code treats these as fixed-width ints instead of unsigned-long bit masks.

**Study notes**
- Verify where this header is consumed in QEMU device code and monitor/reporting paths to understand full event flow.
- Cross-check with corresponding Linux/uapi definitions when auditing compatibility.

