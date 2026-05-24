# Research: sources/graphics/xserver/hw/xfree86/os-support/misc/SlowBcopy.c

Source group: `group-022402-a4a243918ddb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xfree86/os-support/misc/SlowBcopy.c`

**Purpose**
- Provides “slow” byte-copy helpers for XFree86/Xorg OS-support code, mainly for Alpha platforms where bus/MMIO access timing and addressing behavior can require serialized, delay-heavy transfers.
- Base helper `xf86SlowBcopy()` is a simple byte loop used as the generic fallback.

**Important symbols / configuration**
- `xf86SlowBcopy(unsigned char *src, unsigned char *dst, int len)`: generic byte-by-byte copy.
- `xf86SlowBCopyFromBus(...)` and `xf86SlowBCopyToBus(...)`: Alpha-specific bus read/write paths (compiled only under `__alpha__`).
- `__linux__` + `_bus_base()` controls sparse-access detection:
  - `useSparse()` is true when `_bus_base()` returns 0.
  - `SPARSE` is `7` on Alpha/Linux, otherwise `0`.
- Sparse mode logic:
  - Address increment uses `1 << SPARSE` (128-byte stride when `SPARSE=7`).
  - Reads a 32-bit value then extracts the target byte with shift based on `(addr >> SPARSE) & 3`.
  - Writes replicate one byte across a 32-bit word via `(*src) * 0x01010101`.
- `outb(0x80, 0x00)` is issued per transferred byte in sparse mode as an intentional I/O delay/serialization side effect.

**Dependencies**
- Build/config: `<xorg-config.h>` via `HAVE_XORG_CONFIG_H`.
- Xorg headers: `<X11/X.h>`, `"xf86.h"`, `"xf86Priv.h"`, `"xf86_OSlib.h"`, `"compiler.h"`.
- Platform/compiler assumptions: Alpha architecture conditionals, Linux `_bus_base()` symbol, `outb()` availability, `volatile` MMIO semantics.

**Integration role**
- Lives in X server low-level OS-support layer, likely called by architecture-specific or driver-adjacent paths that need conservative bus-safe byte transfers rather than optimized memcpy-style behavior.
- Encapsulates legacy hardware timing quirks so higher layers can call a stable helper API.

**Risks / caveats**
- Extremely slow by design; per-byte `outb` delay is costly.
- Relies on legacy Alpha sparse-memory model and Linux-specific `_bus_base()` behavior; portability is intentionally narrow.
- Casts between pointers and integer addresses; assumes address width compatibility and correct MMIO mapping.
- No bounds/alignment checks beyond caller-provided `count`; misuse can corrupt memory or fault MMIO reads/writes.
- Timing intent in comments (“100 ns delays up to 100 MHz”) is historical and may not map cleanly to modern hardware behavior.

**Study notes**
- Treat this as compatibility/legacy hardware code, not a generic copy utility.
- Key concept to retain: sparse bus mapping requires non-linear address stepping plus byte-lane extraction/injection from 32-bit accesses.
- If tracing runtime usage, search for callers of `xf86SlowBCopyFromBus` / `xf86SlowBCopyToBus` in OS-support and driver code paths to see where sparse mode is still relevant.

