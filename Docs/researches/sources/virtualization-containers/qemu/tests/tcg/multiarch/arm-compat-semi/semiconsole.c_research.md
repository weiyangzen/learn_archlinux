# Research: sources/virtualization-containers/qemu/tests/tcg/multiarch/arm-compat-semi/semiconsole.c

Source group: `group-036964-4d03873beaa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/arm-compat-semi/semiconsole.c`

**Purpose**
- Interactive linux-user semihosting console test for ARM compatibility mode.
- Verifies `SYS_READC` semihosting input path by looping until user types `X`.

**Important symbols / configuration**
- `#define SYS_READC 0x07`: semihosting op used by `__semi_call`.
- `__semi_call(op, arg)` from `semicall.h`: core ABI bridge under test.
- Output strings (`printf`) provide observable behavior for TCG test harness/manual runs.

**Dependencies**
- Standard C headers: `stdio.h`, `stdint.h`.
- Local test interface: `semicall.h` (must provide callable semihosting shim).

**Integration role**
- Acts as a behavioral smoke test for character input semihosting in multiarch ARM compat tests.
- Complements non-interactive semihosting checks by exercising console read semantics.

**Risks / edge cases**
- Interactive loop can hang in automation if no input source is connected.
- Uses `char` for return value; non-ASCII/extended input handling is unspecified.
- Exit condition hardcoded to uppercase `X` only.

**Study notes**
- Good minimal reference for `SYS_READC` call shape and expected host-visible transcript.
- Useful when debugging semihosted stdin routing in linux-user mode.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/arm-compat-semi/semihosting.c`

**Purpose**
- Validates linux-user semihosting memory metadata (`SYS_HEAPINFO`) and termination reporting (`SYS_REPORTEXC`).
- Fails with distinct exit codes/messages when heap/stack invariants are broken.

**Important symbols / configuration**
- `SYS_WRITE0 (0x04)`: writes semihosted C-string status messages.
- `SYS_HEAPINFO (0x16)`: requests heap/stack bounds into a 4-pointer struct.
- `SYS_REPORTEXC (0x18)`: reports semihosting exit status.
- `exit_code` construction is pointer-width aware:
  - 32-bit: immediate `0x20026`.
  - 64-bit: pointer to `exit_block[2] = {0x20026, 0}`.
- `ptr_to_info` and `&ptr_to_info` passing pattern is ABI-significant for this test.

**Dependencies**
- Standard headers: `stdint.h`, `stdlib.h`, `stdio.h`, `string.h`.
- `semicall.h` for `__semi_call`.

**Integration role**
- Core correctness test for ARM compat semihosting ABI handling in QEMU TCG/linux-user.
- Ensures returned memory ranges are sane and consistent with current stack-local address.

**Risks / edge cases**
- Assumes specific `SYS_HEAPINFO` conventions (notably stack-limit interpretation) that may differ across semihosting implementations.
- Pointer ordering checks depend on expected stack growth/address model used by target/runtime.
- Any ABI mismatch in pointer indirection (`&ptr_to_info`) can produce misleading failures.

**Study notes**
- Distinct `exit(1..6)` paths make triage straightforward.
- Demonstrates practical semihosting validation strategy: zero-init result block, call, assert invariants, then signal pass via `SYS_REPORTEXC`.

