# Research: sources/virtualization-containers/qemu/host/include/ppc64/host/cpuinfo.h

Source group: `group-036200-46a00d3e2de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/host/include/ppc64/host/cpuinfo.h`

- **Purpose**: Defines the PPC64 host CPU feature bitmask interface used by QEMU host-side code to detect/query ISA levels and optional instruction-set capabilities.
- **Important symbols/configuration**:
  - `CPUINFO_ALWAYS`: sentinel bit to keep `cpuinfo` non-zero.
  - ISA level bits: `CPUINFO_V2_06`, `CPUINFO_V2_07`, `CPUINFO_V3_0`, `CPUINFO_V3_1`.
  - Feature bits: `CPUINFO_ISEL`, `CPUINFO_ALTIVEC`, `CPUINFO_VSX`, `CPUINFO_CRYPTO`.
  - `extern unsigned cpuinfo;`: global cached feature bitmap.
  - `unsigned cpuinfo_init(void);`: function API for safe initialization/use from constructors.
- **Dependencies**:
  - No direct includes here; this is a standalone public header.
  - Contract implies a platform-specific implementation file that populates `cpuinfo` via constructor logic.
- **Integration role**:
  - Serves as the central capability contract for PPC64 host feature gating.
  - The comment explicitly requires constructor-time callers to use `cpuinfo_init()` instead of directly reading `cpuinfo`, to avoid constructor-order issues.
- **Risks / caveats**:
  - Global mutable state (`cpuinfo`) can be read too early if callers ignore the function interface.
  - `unsigned` bitmask limits extensibility if feature count grows.
  - Constructor-based initialization can be brittle across toolchains/link modes if assumptions are violated.
- **Study notes**:
  - Follow up in the corresponding `.c` implementation to confirm probe source (auxv, kernel interfaces, etc.), idempotence/thread-safety of `cpuinfo_init()`, and exact mapping from host-reported features to these flags.

