# Research: sources/multimedia/sof/src/arch/host/lib/CMakeLists.txt

Source group: `group-025722-dcdbcdb84256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/arch/host/lib/CMakeLists.txt`

### Purpose
Registers host-arch library sources for the SOF build in this directory.

### Important symbols/configuration
- `add_local_sources(sof notifier.c)`
  - Adds `notifier.c` to the `sof` target’s local source list.
  - In this snippet, `ams.c` is **not** listed, which implies either:
    - It is compiled from elsewhere, or
    - It is currently excluded from this host lib unit.

### Dependencies
- Relies on SOF’s CMake macro `add_local_sources` and target naming conventions (`sof`).

### Integration role
Acts as the build wiring point for host-specific lib objects under `arch/host/lib`.

### Risks
- Potential build/config drift if `ams.c` is expected but not added here.
- Hidden coupling to higher-level CMake include order/macros.

### Study notes
- Verify where `ams.c` is actually added in the build graph.
- Check whether host AMS support is optional/feature-gated.

---

## FILE: `sources/multimedia/sof/src/arch/host/lib/ams.c`

### Purpose
Provides host-architecture backend storage/accessor for Asynchronous Messaging Service (AMS) state.

### Important symbols/configuration
- `static struct async_message_service *host_ams;`
  - File-local singleton pointer holding host AMS instance reference.
- `struct async_message_service **arch_ams_get(void)`
  - Returns address of `host_ams` (`**`) so shared code can set/read backend pointer indirectly.

### Dependencies
- `<sof/lib/ams.h>`: AMS type/API contract.
- `<sof/lib/cpu.h>`, `<xtos-structs.h>`: platform/runtime headers; exact usage is implicit in this minimal unit.

### Integration role
Implements the arch hook likely consumed by generic AMS code to obtain architecture-specific storage for AMS context.

### Risks
- Global mutable pointer with no visible synchronization; thread-safety depends on caller/init order.
- No null-checking here; downstream users must handle uninitialized pointer.
- If not compiled (see CMake note), AMS arch hook may be missing at link/runtime.

### Study notes
- Trace `arch_ams_get()` callers to confirm initialization lifecycle.
- Confirm whether host build enables AMS and where `host_ams` is assigned.

---

## FILE: `sources/multimedia/sof/src/arch/host/lib/notifier.c`

### Purpose
Provides host-architecture backend storage/accessor for notifier subsystem state.

### Important symbols/configuration
- `static struct notify *host_notify;`
  - File-local singleton pointer for host notifier context.
- `struct notify **arch_notify_get(void)`
  - Returns address of `host_notify` for indirect set/get by shared notifier logic.

### Dependencies
- `<sof/lib/notifier.h>`: notifier API/type definitions.
- `<ipc/topology.h>`, `<rtos/alloc.h>`: included platform/runtime headers; not directly referenced in this short implementation.

### Integration role
Arch-specific glue enabling common notifier code to interact with host-side notifier pointer storage.

### Risks
- Same global-pointer concerns as AMS: potential race/lifecycle issues if multiple contexts/threads mutate it.
- No internal validation of pointer state before use by consumers.

### Study notes
- Inspect notifier core for expected ownership and assignment path via `arch_notify_get()`.
- Confirm whether host notifier lifetime is single-instance by design or constrained by test harness/runtime.

