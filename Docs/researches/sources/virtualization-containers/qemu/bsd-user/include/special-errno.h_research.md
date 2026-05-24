# Research: sources/virtualization-containers/qemu/bsd-user/include/special-errno.h

Source group: `group-036097-d9d1282e6588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/bsd-user/include/special-errno.h`

**Purpose**
- Defines QEMU-internal errno constants used by BSD user-mode emulation to implement POSIX syscall behavior without exposing these values to guest code.
- Provides a dedicated restart signal (`QEMU_ERESTARTSYS`) for syscall retry handling.

**Important symbols / configuration**
- Include guard: `SPECIAL_ERRNO_H`
- Constant:
  - `#define QEMU_ERESTARTSYS 255`
    - Semantics: indicates a syscall should be restarted.
    - Runtime effect (per comment): main loop rewinds guest PC so the syscall instruction is re-executed after pending signals are handled.

**Dependencies**
- No header includes; standalone macro definition file.
- Depends conceptually on:
  - BSD user-mode syscall dispatch path.
  - Main loop logic that interprets `QEMU_ERESTARTSYS` and performs PC rewind/retry.

**Integration role**
- Acts as a contract between syscall emulation code and the user-mode execution loop.
- Centralizes a special internal errno value so restart behavior is consistent across call sites.

**Risks / caveats**
- Value collision risk if internal errno space is not consistently reserved (comments explicitly warn about avoiding overlap with host/guest errno values).
- Misuse outside intended internal paths could leak non-POSIX errno to guest-visible behavior.
- If restart handling logic and this constant drift out of sync, syscall retry semantics could break (missed retries or incorrect PC handling).

**Study notes**
- Treat `QEMU_ERESTARTSYS` as control-flow signaling, not a guest ABI errno.
- When reviewing related code, verify:
  - Where this macro is returned.
  - Where main loop checks it and rewinds guest PC.
  - That guest-visible errno translation filters out internal values.

