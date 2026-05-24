# Research: sources/virtualization-containers/qemu/include/standard-headers/asm-s390/virtio-ccw.h

Source group: `group-036455-011368e73419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/standard-headers/asm-s390/virtio-ccw.h`

**Purpose**
- Defines minimal ABI-facing constants for `virtio-ccw` on `s390`/`s390x`, used where QEMU mirrors Linux UAPI-style headers.
- Acts as a shared contract for virtio-over-CCW behavior between guest/kernel-facing code and hypervisor integration points.

**Important symbols / configuration**
- `KVM_VIRTIO_CCW_RING_ALIGN = 4096`
- `KVM_S390_VIRTIO_CCW_NOTIFY = 3` (subcode for `diagnose 0x500` virtio hypercall notify path)
- Include guard: `__KVM_VIRTIO_CCW_H`
- License expression indicates dual-compatible syscall header usage.

**Dependencies**
- No direct includes; purely macro definitions.
- Implicit dependency on s390 diagnose instruction semantics and virtio-ccw transport expectations in surrounding code.

**Integration role**
- Provides canonical numeric values consumed by low-level virtio-ccw setup/notify logic.
- Prevents drift in hardcoded constants across emulation, kernel-interface, and transport code.

**Risks**
- ABI breakage if constants diverge from upstream Linux definitions.
- Ring alignment misuse can cause descriptor/ring mapping errors or performance/pathological behavior.
- Hypercall subcode mismatch can silently break guest notify signaling.

**Study notes**
- Treat this as an interface header, not implementation logic.
- Verify downstream users of both macros when auditing virtio-ccw regressions.
- Best follow-up source for behavior: call sites invoking diagnose 500 and vring allocation/setup code.

