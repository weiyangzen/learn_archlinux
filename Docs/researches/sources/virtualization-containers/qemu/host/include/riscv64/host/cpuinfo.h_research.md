# Research: sources/virtualization-containers/qemu/host/include/riscv64/host/cpuinfo.h

Source group: `group-036202-14428bb70c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/host/include/riscv64/host/cpuinfo.h`

### Purpose
Defines the RISC-V host CPU feature bitmask interface used by QEMU host-side code, plus initialization access for safe feature discovery across constructors.

### Important symbols / configuration
- `CPUINFO_ALWAYS (1u << 0)`: sentinel bit to keep `cpuinfo` nonzero.
- Feature flags (bitmask):
  - `CPUINFO_ZBA`
  - `CPUINFO_ZBB`
  - `CPUINFO_ZBS`
  - `CPUINFO_ZICOND`
  - `CPUINFO_ZVE64X`
- Globals:
  - `extern unsigned cpuinfo;` host feature bitset, constructor-initialized.
  - `extern unsigned riscv_lg2_vlenb;` likely log2(vector register byte length), shared host capability parameter.
- Init API:
  - `unsigned cpuinfo_init(void);` explicit init/access path for constructor-safe use.

### Dependencies
- No direct includes; depends on a matching implementation unit that:
  - sets `cpuinfo` / `riscv_lg2_vlenb`,
  - implements `cpuinfo_init()`,
  - performs CPU feature probing on RISC-V host.

### Integration role
- Serves as a low-level contract between host feature detection and higher-level codegen/acceleration paths.
- Bit flags allow fast runtime gating for ISA-extension-specific optimizations or instruction selection.
- `cpuinfo_init()` is the safe entry for other constructors that cannot trust global constructor order.

### Risks
- Constructor-order hazard is explicitly documented; using `cpuinfo` directly in constructors can read uninitialized state.
- Bitmask growth risk: adding new flags requires synchronized updates in probing and all feature checks.
- `unsigned` width assumptions are implicit; portability depends on consistent flag usage within width limits.

### Study notes
- Track all call sites of `cpuinfo` vs `cpuinfo_init()` to confirm constructor-safe usage.
- Locate implementation of probing logic to map each bit to actual host ISA detection rules.
- Check how `riscv_lg2_vlenb` influences vectorized code paths and whether fallback behavior exists when absent/zero.

