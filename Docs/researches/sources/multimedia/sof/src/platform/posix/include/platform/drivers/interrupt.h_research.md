# Research: sources/multimedia/sof/src/platform/posix/include/platform/drivers/interrupt.h

Source group: `group-026074-e1517ffb7c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/posix/include/platform/drivers/idc.h`

**Purpose**
- POSIX-platform shim for IDC (inter-core/inter-processor communication) driver API.
- Provides a build-compatible `idc_send_msg()` for environments that do not model real hardware IDC.

**Important symbols / configuration**
- `idc_send_msg(struct idc_msg *msg, uint32_t mode)` is `static inline` and always returns `0`.
- Forward declaration: `struct idc_msg;`
- Include guard: `PLATFORM_POSIX_DRIVERS_IDC_H`.

**Dependencies**
- `<stdint.h>` for `uint32_t`.
- `<rtos/idc.h>` for shared IDC interface/types expected by RTOS code.

**Integration role**
- Lets common SOF code compile/run on POSIX test/simulation targets without platform IDC backend.
- Acts as a no-op success path, likely for unit/integration tests that do not require real IPC behavior.

**Risks**
- Silent success can hide missing IPC behavior or sequencing bugs.
- `msg` and `mode` are ignored; tests may pass while production paths would fail or block.
- If callers assume delivery side effects, POSIX behavior diverges from hardware platforms.

**Study notes**
- Trace callsites of `idc_send_msg()` to identify whether any test relies on actual remote handling.
- Check whether other POSIX mocks simulate message consumption elsewhere; if not, this is purely stubbed.


## FILE: `sources/multimedia/sof/src/platform/posix/include/platform/drivers/interrupt.h`

**Purpose**
- Minimal POSIX interrupt platform header to satisfy shared interrupt-driver includes.

**Important symbols / configuration**
- `#define PLATFORM_IRQ_FIRST_CHILD 0`
- Include guard: `PLATFORM_POSIX_PLATFORM_DRIVERS_INTERRUPT_H`.

**Dependencies**
- No includes; standalone macro-only header.

**Integration role**
- Provides required platform IRQ numbering baseline for generic code paths.
- Indicates a simplified/no-hierarchy IRQ model for POSIX target.

**Risks**
- Hardcoded `0` may be semantically wrong if code expects nonzero offset on real platforms.
- Can mask IRQ domain mapping issues during POSIX-based testing.

**Study notes**
- Locate uses of `PLATFORM_IRQ_FIRST_CHILD` to confirm assumptions about IRQ tree layout.
- Compare with non-POSIX platform implementations to understand expected offset semantics.

