# Research: sources/virtualization-containers/qemu/accel/stubs/nitro-stub.c

Source group: `group-036064-c6e8367a05d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/accel/stubs/hvf-stub.c`

- **Purpose**: Provides fallback symbols for HVF (Apple Hypervisor Framework) when HVF accel is not built/linked.
- **Important symbols/config**:
  - `bool hvf_allowed`, `hvf_kernel_irqchip`, `hvf_nested_virt`: global capability/feature flags with stub defaults (`false` via zero-init).
  - `hvf_nested_virt_enable(bool)`: intentional no-op.
- **Dependencies**: `qemu/osdep.h`, `system/hvf.h`.
- **Integration role**: Satisfies linker and lets common machine init code call HVF hooks unconditionally (notably ARM `virt` path per comment) without `#ifdef` branching.
- **Risks**:
  - Silent no-op may hide missing HVF support unless callers check `hvf_allowed`.
  - Feature probing logic must not infer support from function presence alone.
- **Study notes**: The inline comment documents an important init-order constraint: call sites may execute before accelerator selection is finalized.

---

## `sources/virtualization-containers/qemu/accel/stubs/kvm-stub.c`

- **Purpose**: Comprehensive KVM fallback implementation for non-KVM builds/platforms.
- **Important symbols/config**:
  - Global state/flags: `kvm_state`, `kvm_allowed`, irqchip/MSI/memslot-related booleans.
  - Stubbed operations return conservative defaults:
    - `false`/`0` for capability queries (`kvm_has_sync_mmu`, dirty-ring, memslots, etc.).
    - `-ENOSYS` for unsupported operational APIs (MSI routing, irqfd, guest_memfd creation).
    - `1` from `kvm_on_sigbus*` (caller-defined handling path; indicates no KVM-specific recovery).
- **Dependencies**: `qemu/osdep.h`, `system/kvm.h`, `hw/pci/msi.h`.
- **Integration role**: Central compatibility layer so generic device/IRQ/memory code can compile and call KVM entry points even when KVM is absent.
- **Risks**:
  - No-op notifier registration/removal can suppress expected side effects if guards are missing.
  - `-ENOSYS` propagation quality depends on caller error handling; weak checks can degrade to runtime misbehavior.
  - Global flags default false; any code assuming explicit init could mis-detect availability.
- **Study notes**: This file is a map of the KVM surface area used by common code paths; useful for dependency auditing and for identifying where accel-agnostic abstractions leak KVM semantics.

---

## `sources/virtualization-containers/qemu/accel/stubs/meson.build`

- **Purpose**: Registers all accelerator stub sources into `stub_ss`.
- **Important symbols/config**: `stub_ss.add(files(...))` lists `hvf/kvm/nitro/mshv/nvmm/tcg/whpx/xen` stubs.
- **Dependencies**: Meson build graph (`stub_ss` aggregation target defined elsewhere).
- **Integration role**: Build-time switchboard ensuring fallback objects are always available when real accelerator objects are not selected.
- **Risks**:
  - Missing entry causes link failures for unresolved accel symbols.
  - Incorrect inclusion order is usually low risk in C, but duplicate symbol conflicts can appear if both real and stub variants are linked improperly.
- **Study notes**: Treat this file as authoritative inventory for stub coverage.

---

## `sources/virtualization-containers/qemu/accel/stubs/mshv-stub.c`

- **Purpose**: Stubs for Microsoft Hypervisor (MSHV) accelerator interfaces.
- **Important symbols/config**:
  - `bool mshv_allowed` capability flag.
  - IRQ/MSI/irqfd functions return `-ENOSYS` or no-op (`commit_routes`, `release_virq`).
- **Dependencies**: `qemu/osdep.h`, `hw/pci/msi.h`, `system/mshv.h`.
- **Integration role**: Allows shared PCI/MSI and irq routing code to reference MSHV hooks without conditional compilation.
- **Risks**:
  - Caller paths that don’t gate on `mshv_allowed` may try unsupported flows and only fail late with `-ENOSYS`.
- **Study notes**: Interface closely mirrors KVM-style IRQ routing APIs, indicating intentional backend parity.

---

## `sources/virtualization-containers/qemu/accel/stubs/nitro-stub.c`

- **Purpose**: Minimal fallback for Nitro accelerator presence signaling.
- **Important symbols/config**: `bool nitro_allowed` only.
- **Dependencies**: `qemu/osdep.h`.
- **Integration role**: Exposes global availability symbol so generic accel selection logic can compile.
- **Risks**:
  - No functional stubs beyond the flag imply either very small current API surface or symbols defined elsewhere; future Nitro API expansion must add stubs to avoid linker breaks.
- **Study notes**: Newly dated copyright year suggests recently introduced/expanded accel path.

---

## `sources/virtualization-containers/qemu/accel/stubs/nvmm-stub.c`

- **Purpose**: NVMM (NetBSD VMM) fallback symbols.
- **Important symbols/config**: `bool nvmm_allowed`.
- **Dependencies**: `qemu/osdep.h`, `system/nvmm.h`.
- **Integration role**: Provides availability flag for build/runtime gating when NVMM backend is absent.
- **Risks**:
  - Like Nitro, minimal stub surface can become stale if `system/nvmm.h` API grows.
- **Study notes**: Pure flag-only stub; good signal that most NVMM calls are likely isolated behind stronger compile-time guards elsewhere.

---

## `sources/virtualization-containers/qemu/accel/stubs/tcg-stub.c`

- **Purpose**: Defines a hard-fail stub for `cpu_loop_exit` when TCG support is unavailable.
- **Important symbols/config**: `G_NORETURN void cpu_loop_exit(CPUState *cpu)` -> `g_assert_not_reached()`.
- **Dependencies**: `qemu/osdep.h`, `exec/cpu-common.h`.
- **Integration role**: Ensures symbol resolution while explicitly crashing if a TCG-only control path executes without TCG.
- **Risks**:
  - Immediate abort if mistakenly reached; this is deliberate but can obscure higher-level misconfiguration cause unless logs are clear.
- **Study notes**: Different philosophy from no-op stubs: this path is considered logically unreachable and treated as invariant enforcement.

---

## `sources/virtualization-containers/qemu/accel/stubs/whpx-stub.c`

- **Purpose**: WHPX (Windows Hypervisor Platform) fallback globals.
- **Important symbols/config**: `bool whpx_allowed`, `whpx_irqchip_in_kernel`.
- **Dependencies**: `qemu/osdep.h`, `system/whpx.h`.
- **Integration role**: Supplies capability flags for accel/irqchip decision logic on non-WHPX builds.
- **Risks**:
  - False defaults may alter IRQchip selection behavior if caller logic does not separate “unsupported backend” from “supported but disabled feature.”
- **Study notes**: Flag naming parallels KVM/HVF conventions, supporting cross-backend gating patterns.

---

## `sources/virtualization-containers/qemu/accel/stubs/xen-stub.c`

- **Purpose**: Xen fallback with minimal API coverage.
- **Important symbols/config**:
  - `bool xen_allowed`.
  - `qmp_xen_set_global_dirty_log(bool, Error **)`: no-op QMP command handler stub.
- **Dependencies**: `qemu/osdep.h`, `system/xen.h`, `qapi/qapi-commands-migration.h`.
- **Integration role**: Keeps Xen-related QMP/migration command surface linkable even without Xen backend.
- **Risks**:
  - No-op QMP handler can produce surprising behavior if management layers assume effect; error reporting is absent in stub.
- **Study notes**: Inclusion of migration QAPI header indicates Xen dirty logging is wired into migration control plane, even when stubbed.

