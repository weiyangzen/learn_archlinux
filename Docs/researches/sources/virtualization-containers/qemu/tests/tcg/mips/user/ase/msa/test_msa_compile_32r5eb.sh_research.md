# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_compile_32r5eb.sh

Source group: `group-036933-1708e08ff02b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/README`
- **Purpose:** Defines the intended workflow for MIPS MSA TCG tests: cross-compile test binaries, then run them in QEMU user mode.
- **Key config/symbols:** Example toolchain `/opt/img/bin/mips-img-linux-gnu-gcc`; flags `-EL -static -mabi=64 -march=mips64r6 -mmsa`; runtime `qemu-mips64el -cpu I6400`.
- **Dependencies:** MIPS cross-compiler toolchain, QEMU user-mode binaries, MSA-capable emulated CPU model (`I6400`/`I6500` class).
- **Integration role:** Entry-point documentation tying per-arch compile/run scripts into a reproducible sequence (`test_msa_compile.sh`, `test_msa_run.sh`).
- **Risks:** Assumes fixed toolchain paths and specific CPU names; environment portability is low.
- **Study notes:** Treat this file as the compatibility contract for all `test_msa_compile_*` and `test_msa_run_*` scripts.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_compile_32r5eb.sh`
- **Purpose:** Bulk-compiles MSA test sources for **MIPS32r5 big-endian** into `/tmp/*_32r5eb`.
- **Key config/symbols:** Compiler `/opt/mti/bin/mips-mti-linux-gnu-gcc`; flags `-EB -static -mabi=32 -march=mips32r5 -mmsa -mno-odd-spreg -mfp64 -mnan=2008`.
- **Dependencies:** `mti` toolchain, source subdirs (`bit-count`, `int-add`, `shift`, etc.), writable `/tmp`.
- **Integration role:** Producer stage for `test_msa_run_32r5eb.sh`; naming suffix `_32r5eb` is the join key.
- **Risks:** Very high duplication; hardcoded absolute paths; potential `/tmp` artifact collisions across concurrent runs.
- **Study notes:** Covers many instruction families (bit ops, arithmetic, compare, dot-product, pack/interleave/shift), giving broad ISA surface coverage.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_compile_32r5el.sh`
- **Purpose:** Same compile matrix as 32r5eb, but for **MIPS32r5 little-endian**.
- **Key config/symbols:** Same flags except `-EL`; outputs `/tmp/*_32r5el`.
- **Dependencies:** Same as 32r5eb, plus matching little-endian runtime script expectations.
- **Integration role:** Endianness twin of 32r5eb; feeds `test_msa_run_32r5el.sh`.
- **Risks:** Drift risk vs 32r5eb if one list changes and the other does not.
- **Study notes:** Compare line-by-line with 32r5eb to detect missing tests; only endianness/suffix should differ.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_compile_64r6eb.sh`
- **Purpose:** Bulk-compiles MSA tests for **MIPS64r6 big-endian** into `/tmp/*_64r6eb`.
- **Key config/symbols:** Compiler `/opt/img/bin/mips-img-linux-gnu-gcc`; flags `-EB -static -mabi=64 -march=mips64r6 -mmsa`.
- **Dependencies:** `img` toolchain, same source family directories, writable `/tmp`.
- **Integration role:** Producer stage for `test_msa_run_64r6eb.sh`; targets r6/I6400-class execution profile.
- **Risks:** Same duplication and hardcoded-path issues; no visible failure guards in snippet.
- **Study notes:** Notably simpler flags than 32r5 scripts (no `-mfp64/-mnan=2008/-mno-odd-spreg`), reflecting ISA/profile differences.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_compile_64r6el.sh`
- **Purpose:** 64-bit little-endian compile matrix for MSA tests.
- **Key config/symbols:** Same as 64r6eb with `-EL`; outputs `/tmp/*_64r6el`.
- **Dependencies:** `img` toolchain + source tree + `/tmp`.
- **Integration role:** Feeds `test_msa_run_64r6el.sh`; endian counterpart to 64r6eb.
- **Risks:** Manual sync risk with 64r6eb list; artifact namespace in `/tmp` still global.
- **Study notes:** Expected diffs vs 64r6eb are only endianness flag and output suffix.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_run_32r5eb.sh`
- **Purpose:** Executes all compiled `_32r5eb` binaries under QEMU user-mode.
- **Key config/symbols:** `PATH_TO_QEMU="../../../../../../mips-linux-user/qemu-mips"` and `-cpu P5600`.
- **Dependencies:** QEMU `qemu-mips`, compiled `/tmp/test_msa_*_32r5eb` artifacts.
- **Integration role:** Consumer stage paired with `test_msa_compile_32r5eb.sh`.
- **Risks:** Fails if compile stage incomplete; fixed relative QEMU path is fragile; no visible selective retry/filtering.
- **Study notes:** CPU model choice (`P5600`) maps to 32r5 profile and is a key correctness parameter.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_run_32r5el.sh`
- **Purpose:** Executes little-endian 32r5 MSA binaries.
- **Key config/symbols:** `PATH_TO_QEMU="../../../../../../mipsel-linux-user/qemu-mipsel"` with `-cpu P5600`.
- **Dependencies:** `qemu-mipsel` plus `/tmp/*_32r5el` outputs.
- **Integration role:** Runtime twin of 32r5eb for endian coverage.
- **Risks:** Same fragility/duplication as 32r5eb run script.
- **Study notes:** Endian validation depends on this script using `mipsel` binary consistently with `_32r5el` artifacts.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_run_64r6eb.sh`
- **Purpose:** Runs `_64r6eb` artifacts in QEMU user mode.
- **Key config/symbols:** `PATH_TO_QEMU="../../../../../../mips64-linux-user/qemu-mips64"` and `-cpu I6400`.
- **Dependencies:** `qemu-mips64`, compiled 64r6 big-endian binaries in `/tmp`.
- **Integration role:** Consumer stage for `test_msa_compile_64r6eb.sh`.
- **Risks:** CPU/path hardcoding; massive command list increases maintenance overhead.
- **Study notes:** `I6400` aligns with README guidance for MSA-enabled r6 testing.

## `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/test_msa_run_64r6el.sh`
- **Purpose:** Runs `_64r6el` binaries for 64-bit little-endian MSA coverage.
- **Key config/symbols:** `PATH_TO_QEMU="../../../../../../mips64el-linux-user/qemu-mips64el"` with `-cpu I6400`.
- **Dependencies:** `qemu-mips64el` and corresponding compile artifacts.
- **Integration role:** Final execution lane for 64r6 little-endian in the test matrix.
- **Risks:** Same path/sync/duplication issues; easy to desync from compile script if edited manually.
- **Study notes:** Together with 64r6eb, this script provides endian-pair runtime verification for identical instruction-family sets.

