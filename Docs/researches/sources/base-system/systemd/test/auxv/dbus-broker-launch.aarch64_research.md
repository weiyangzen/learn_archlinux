# Research: sources/base-system/systemd/test/auxv/dbus-broker-launch.aarch64

Source group: `group-008900-20066073770a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/auxv/.gitattributes`
- Purpose: marks all fixture files in this directory as non-text generated binaries.
- Important symbols/configuration: `/*.* -whitespace`, `/*.* binary`, `/*.* generated`.
- Dependencies: Git attribute handling; Meson install logic excludes `.gitattributes` itself when installing testdata.
- Integration role: protects raw auxv blobs from whitespace diffs/normalization and signals they are machine-produced fixtures.
- Risks: treating these as editable text can corrupt fixture bytes and silently invalidate parser tests.
- Study notes: this file is metadata only; behavior under test lives in `src/test/test-coredump-util.c` + `src/shared/coredump-util.c`.

### `sources/base-system/systemd/test/auxv/bash.riscv64`
- Purpose: 64-bit little-endian RISC-V auxv fixture.
- Important symbols/configuration: consumed as `ELFCLASS64`; expected `AT_SECURE=0`, `uid/euid/gid/egid=1001`.
- Dependencies: `parse_auxv()` key handling (`AT_SECURE`, `AT_UID`, `AT_EUID`, `AT_GID`, `AT_EGID`, `AT_NULL`).
- Integration role: validates unprivileged non-root user parsing on 64-bit LE data.
- Risks: architecture-specific fields (cache/HWCAP) are present but ignored by parser, so regressions there won’t be caught.
- Study notes: dump shows normal terminator (`AT_NULL=0`) and consistent user/group IDs.

### `sources/base-system/systemd/test/auxv/cat.s390x`
- Purpose: 64-bit big-endian s390x auxv fixture.
- Important symbols/configuration: tested on big-endian branch; expected `AT_SECURE=0`, all IDs `3481`.
- Dependencies: `ELFCLASS64` path plus native-endian unaligned reads in parser.
- Integration role: coverage for big-endian auxv decoding and identity extraction.
- Risks: this path is only exercised on big-endian builds, so little-endian CI may miss breakage.
- Study notes: must be interpreted as big-endian (`dump-auxv.py -b -6`), otherwise values appear as unknown garbage.

### `sources/base-system/systemd/test/auxv/dbus-broker-launch.aarch64`
- Purpose: 64-bit little-endian AArch64 auxv for a root-started but non-secure case.
- Important symbols/configuration: expected `AT_SECURE=0`, `uid/euid/gid/egid=0`.
- Dependencies: `test_parse_auxv_one()` fixture load + `parse_auxv(ELFCLASS64, ...)`.
- Integration role: verifies parser does not infer secure mode from root IDs alone.
- Risks: if logic later conflates root UID with secure exec, this fixture should catch it.
- Study notes: includes typical AArch64 entries (`AT_PLATFORM`, `AT_HWCAP2`) that parser ignores.

### `sources/base-system/systemd/test/auxv/dbus-broker-launch.amd64`
- Purpose: 64-bit little-endian x86_64 analog of the previous root/non-secure case.
- Important symbols/configuration: expected `AT_SECURE=0`, all IDs `0`.
- Dependencies: same parser/test harness as other amd64 fixtures.
- Integration role: cross-arch confirmation of root + non-secure semantics.
- Risks: fixture may age if upstream kernel auxv layout changes, but parser depends mainly on key/value pairs and terminator.
- Study notes: contains standard amd64 auxv set (`AT_SYSINFO_EHDR`, `AT_HWCAP2`, `AT_PLATFORM`).

### `sources/base-system/systemd/test/auxv/polkitd.aarch64`
- Purpose: second AArch64 root/non-secure fixture from a different binary.
- Important symbols/configuration: expected `AT_SECURE=0`, all IDs `0`.
- Dependencies: same `ELFCLASS64` parser path.
- Integration role: broadens fixture diversity so behavior is not tied to one executable image.
- Risks: largely duplicates dbus-broker-launch.aarch64 semantics; low unique signal beyond data variance.
- Study notes: useful as redundancy against accidental fixture-specific assumptions.

### `sources/base-system/systemd/test/auxv/resolved.arm32`
- Purpose: 32-bit little-endian ARM auxv fixture.
- Important symbols/configuration: consumed as `ELFCLASS32`; expected `AT_SECURE=0`, IDs all `193`.
- Dependencies: `parse_auxv32()` path and 32-bit key/value width handling.
- Integration role: validates 32-bit parsing for non-root, non-secure execution.
- Risks: 32-bit coverage is critical; regressions in word-size math would first surface here.
- Study notes: dump with `-l -3` shows clean `AT_NULL` termination and ARM-specific values.

### `sources/base-system/systemd/test/auxv/sleep.i686`
- Purpose: 32-bit x86 unprivileged baseline fixture.
- Important symbols/configuration: expected `AT_SECURE=0`, IDs all `1000`.
- Dependencies: `parse_auxv32()` and test loop that shifts data by offsets `0..7` to test unaligned reads.
- Integration role: checks both identity extraction and unaligned buffer safety on 32-bit records.
- Risks: file includes trailing zero pairs after `AT_NULL`; parser returns at first terminator, so trailing-garbage handling is not strict.
- Study notes: includes `AT_SYSINFO` (32-bit specific) but parser intentionally ignores it.

### `sources/base-system/systemd/test/auxv/sleep32.i686`
- Purpose: 32-bit x86 setgid-like secure fixture.
- Important symbols/configuration: expected `AT_SECURE=1`, `uid/euid/gid=1000`, `egid=10`.
- Dependencies: `AT_SECURE` and `AT_EGID` extraction in `parse_auxv32()`.
- Integration role: validates permission-changing exec behavior in 32-bit path.
- Risks: if parser mishandles early `AT_NULL` or ignores `AT_SECURE`, coredump permission decisions could be wrong.
- Study notes: test comment says this represents `chgrp` + `chmod g+s` scenario.

### `sources/base-system/systemd/test/auxv/sleep64.amd64`
- Purpose: 64-bit x86_64 secure fixture matching the 32-bit setgid scenario.
- Important symbols/configuration: expected `AT_SECURE=1`, `uid/euid/gid=1000`, `egid=10`.
- Dependencies: `parse_auxv64()` path and same unaligned-offset harness.
- Integration role: ensures secure-mode + changed EGID behavior is correct on 64-bit LE.
- Risks: only one 64-bit setgid-style sample; broader variance (different uid/gid mixes) is not covered.
- Study notes: good counterpart to `sleep32.i686` for cross-width consistency.

### `sources/base-system/systemd/test/auxv/sudo.aarch64`
- Purpose: 64-bit AArch64 setuid-root-style secure fixture.
- Important symbols/configuration: expected `AT_SECURE=1`, `uid/gid/egid=1494200408`, `euid=0`.
- Dependencies: parser’s `AT_EUID`/`AT_UID` distinction and secure-flag handling.
- Integration role: verifies coredump auxv parsing for elevated effective UID with non-root real UID.
- Risks: very large UID value stresses type conversion; mishandling could truncate or sign-extend.
- Study notes: this is the strongest fixture for “privilege transition” semantics in the set.

### `sources/base-system/systemd/test/auxv/sudo.amd64`
- Purpose: 64-bit x86_64 setuid-root-style secure fixture.
- Important symbols/configuration: expected `AT_SECURE=1`, `uid/gid/egid=1000`, `euid=0`.
- Dependencies: `parse_auxv64()` key dispatch and value assignment.
- Integration role: mainstream architecture validation of sudo-like secure exec parsing.
- Risks: if `AT_EUID` is missed but `AT_UID` is present, security-sensitive downstream decisions may be wrong.
- Study notes: complements `sudo.aarch64`; together they provide cross-arch setuid coverage.

