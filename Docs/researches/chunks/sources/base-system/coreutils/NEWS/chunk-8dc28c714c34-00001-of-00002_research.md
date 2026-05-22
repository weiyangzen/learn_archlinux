# Chunk Research: `sources/base-system/coreutils/NEWS` (chunk-8dc28c714c34-00001-of-00002)

## Scope
- Source file: `sources/base-system/coreutils/NEWS`
- Byte range analyzed: `0-262144`
- Approximate line span in full file: `1-6333`
- Analysis boundary notes:
  - Chunk starts at file header and includes all top-level sections through line 6333.
  - Chunk ends mid-sentence in release `4.5.5` (`cut` bullet is truncated at `output STRING between r`).
  - Remaining text for that final bullet and later history is in chunk `00002-of-00002`.

## High-Level Role Of This Chunk
This chunk is release-history documentation (NEWS), not executable implementation. It records command-line surface changes, behavior changes, bug fixes, performance updates, and build/configuration changes across a very wide version window: current unreleased notes, stable `9.11` back through older `5.x` and into `4.5.x`. For repository research, it provides a historical contract for utility semantics and compatibility expectations.

## Visible APIs, Config, And Data

### User-facing command/API surface documented in this chunk
- High-churn commands with repeated semantics/option updates:
  - `cp`, `mv`, `install`, `ln`, `rm`, `ls`, `du`, `df`, `tail`, `sort`, `cut`, `date`, `cksum`, `fold`, `od`, `stat`, `timeout`, `wc`, `numfmt`, `readlink`, `realpath`, `split`, `paste`, `join`, `shred`, `printf`, `nohup`, `expr`, `test`, `who`.
- New/changed options and aliases (representative examples visible in this chunk):
  - `cut`: multibyte support; `-w/--whitespace-delimited`; `-O` alias for `--output-delimiter`; `-F` alias for `-w -O ' '`.
  - `tail`: `--debug`; follow-mode handling changes for certain filesystems; `--pid` race/termination handling fixes.
  - `du`: short `-A` for `--apparent-size`.
  - `configure`: `--enable-single-binary=hardlinks`; `--enable-manual-url`; `--disable-bold-man-page-references`; `--enable-install-program=kill,uptime`.
  - `cksum`: `-a sha2`/`-a sha3` expansion and check-format behavior evolution.
  - `readlink`: canonicalization modes are introduced in historical sections (`-e`/`-m`).
- Behavior contracts explicitly noted as changed:
  - width interpretation in `ls -w` and `fmt -w` (inclusive maximum).
  - `timeout` signal propagation and ignored-signal behavior.
  - checksum diagnostics now using shell quoting where required.
  - multi-call binary dispatch/`--help`/`--version` processing nuances.

### Build/configuration and packaging signals
- Build-time feature gating and optional programs:
  - Systemd-aware behavior behind `--enable-systemd`.
  - SELinux-related build behavior (`--with-selinux` / `--without-selinux`) and stubs.
  - Optional install programs now required for `kill`/`uptime` in certain releases.
- Single-binary installation modes:
  - `symlinks`, `shebangs`, and added `hardlinks` mode.
- Documentation/help formatting pipeline:
  - Option name markup and manual hyperlinks in `--help` and manpages; runtime disable via `TERM=dumb`.

### Data and domain conventions surfaced
- Filesystem type handling tables evolve (`df --local`, `tail -f` follow strategy by fs type including `guest-memfd`).
- Locale/multibyte character handling is a recurring data-domain axis:
  - multibyte delimiters (`cut`, `paste`, `nl`), blank classification (`fold`, `join`, `numfmt`, `uniq`), UTF-8 performance notes (`wc -m`).
- Large-number/boundary correctness:
  - multiple SIZE_MAX/UINTMAX/OFF_T/PATH_MAX boundary fixes and overflow diagnostics.

## Control Flow And Behavioral Progression (Document-Level)
This file’s “control flow” is chronological, moving release-by-release from newest to oldest:

1. Current development + latest stable (`?.?`, `9.11`, `9.10`, `9.9`, `9.8`)
- Concentrates on correctness bugs, multibyte expansion, container/systemd edge cases, and throughput improvements (zero-copy I/O, SIMD/Neon/AVX accelerations).
- Frequent fixes in signal/write-error handling ensure commands terminate promptly and propagate errors more reliably.

2. Mid-era modern releases (`9.7` down through `8.x`)
- Expands compatibility aliases, parsing/format behavior, and diagnostics robustness.
- Repeated refinements to filesystem-awareness, sparse file handling, and sort/checksum semantics.

3. Historical major-changes sections (`7.x`, `6.x`, `5.x`, `4.5.x` visible here)
- Captures introduction and later adjustments of options now considered baseline.
- Preserves historical incompatibilities, deprecations, and POSIX-alignment decisions.
- Ends inside an old `4.5.5` item, indicating continuity into the next chunk.

## Dependencies And Platform Signals

### External/platform dependencies surfaced
- libc and compiler interactions:
  - explicit mentions of GLIBC behavior and regressions, clang-specific allocation handling, C23 type-check strictness.
- OS/kernel/runtime-specific branches:
  - Linux-specific zero-copy improvements and subreaper behavior.
  - GNU/Hurd, AIX, Solaris, macOS/MSYS2, Android API-level build portability notes.
- init/subreaper/runtime process model dependencies in `timeout`.

### Standards/interoperability dependencies
- POSIX behavior alignment appears throughout historical entries.
- Compatibility targets include FreeBSD/macOS and busybox/toybox option forms.
- Output formats and escaping rules are adjusted for safer shell/toolchain interoperability.

## Risks And Fragility Points
- Script-compatibility risk from semantics drift:
  - options that historically changed meaning (`cut -c/-n`, width semantics, `timeout` signal rules) can break version-agnostic scripts.
- Locale/multibyte risk:
  - behavior now depends more accurately on multibyte and locale classification; scripts assuming byte-only logic may mis-handle text.
- Boundary/overflow security risk:
  - numerous heap/read-buffer overrun and integer-boundary fixes indicate historically sensitive parsing and width/tab/count paths.
- Environment/runtime sensitivity:
  - output formatting can change with terminal environment (`TERM=dumb`) and systemd/session integration choices.
- Filesystem-dependent behavior:
  - sparse files, seek-hole behavior, copy offload, and follow-mode differences can change correctness/performance by fs type and kernel/libc version.

## Unresolved Cross-Chunk References
- Chunk end truncation:
  - final entry in `4.5.5` (`cut ... --output-delimiter`) is incomplete in this chunk and must be completed from chunk `00002-of-00002`.
- Long-range chronology dependencies:
  - many entries reference bugs introduced in prior versions (“introduced in ...”); full causal chains span both chunks.
- File-wide interpretation:
  - this chunk contains almost all modern-to-mid historical context, while chunk 2 contains the tail of the oldest section and license/lineage footer needed for complete file closure.

## Chunk-Only Conclusion
This chunk is the primary body of `coreutils/NEWS`, documenting a long evolution of CLI contracts, build knobs, and behavior guarantees. The dominant technical themes are: safer boundary handling, stronger signal/write-error semantics, multibyte/locale correctness, filesystem- and platform-specific robustness, and expanding compatibility with external ecosystems (POSIX, BSD/macOS, busybox/toybox). The only structural incompleteness within this chunk is the truncated final `4.5.5` bullet, resolved by the next chunk.
