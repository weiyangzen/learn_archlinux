# Research: sources/virtualization-containers/qemu/tests/tcg/m68k/Makefile.target

Source group: `group-036928-fa12cf9a306c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/m68k/Makefile.target`
- **Purpose:** m68k-specific test registration for QEMU TCG tests; currently includes `trap` and `denormal`.
- **Important symbols/configuration:** `VPATH += $(SRC_PATH)/tests/tcg/m68k` controls source lookup; `TESTS += trap denormal` appends local test binaries to the test set.
- **Dependencies:** Relies on the parent TCG test harness (`SRC_PATH`, shared make rules, test discovery conventions).
- **Integration role:** This is the hook that makes `trap.c` and `denormal.c` part of automated m68k TCG coverage.
- **Risks:** Minimal logic here, but misconfigured `VPATH`/`TESTS` would silently drop coverage or break build lookup.
- **Study notes:** Comment says “masking out broken tests,” but this snippet only adds tests; masking behavior likely exists in surrounding make infrastructure not shown here.

### `sources/virtualization-containers/qemu/tests/tcg/m68k/denormal.c`
- **Purpose:** Validates m68k extended-precision `long double` behavior for denormal/edge-range multiplication by comparing compile-time and runtime results.
- **Important symbols/configuration:** `test[][3]` stores `(x, y, x*y)` triples; `dump_ld()` prints hexadecimal floating form and unpacked fields (`exp`, `h`, `l`) for mismatch diagnostics; `volatile` reduces optimization folding around test data.
- **Dependencies:** Standard C headers (`stdio.h`, `stdint.h`) and target ABI/layout assumptions for `long double` bitfields.
- **Integration role:** Acts as a deterministic numeric correctness check in TCG, targeting softfloat/emulation correctness for m68k extended format corner cases.
- **Risks:** Uses union/bitfields over `long double` representation, which is implementation/endianness/compiler-layout sensitive; intended for this target environment but not fully portable C semantics.
- **Study notes:** Core oracle is “build-time computed product equals runtime product”; failures indicate divergence in emulated arithmetic or runtime codegen path.

### `sources/virtualization-containers/qemu/tests/tcg/m68k/trap.c`
- **Purpose:** Exhaustive signal/exception conformance test for m68k trap-related instructions and faulting behaviors, including PC/si_addr expectations.
- **Important symbols/configuration:** Global expectations (`expect_sig`, `expect_si_code`, `expect_si_addr`, `expect_mc_pc`) consumed by `sig_handler`; macros `FMT0_STR`/`FMT2_STR` synthesize assembly with labeled trap sites and expected return/trap addresses; `CHECK_SIG` enforces each trap fired.
- **Dependencies:** GNU/Linux signal + ucontext internals (`sigaction`, `siginfo_t`, `ucontext_t`, `mcontext_t`, `gregs[R_PC]`), GNU inline asm, m68k ISA (`chk`, `chk2`, `cmp2`, `trap`, `trapv`, conditional traps, FP traps, divide instructions).
- **Integration role:** High-value architectural regression suite ensuring TCG m68k exception mapping aligns with expected POSIX signal type/code/address/PC semantics, including extension-word PC accounting.
- **Risks:** Strongly platform/libc/ABI specific (`R_PC`, `si_code` values, signal semantics); brittle to toolchain syntax differences and host kernel behavior; dense inline asm makes maintenance/error isolation hard.
- **Study notes:** Test split is meaningful: first validates non-trapping CCR behavior (`cmp2`/in-range `chk2`), then validates trapping cases and exact metadata. Special cases intentionally verify instruction-length accounting in exception stack frame computations.

