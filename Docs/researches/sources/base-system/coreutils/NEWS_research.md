# Research: sources/base-system/coreutils/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/coreutils/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/coreutils/NEWS/chunk-8dc28c714c34-00001-of-00002_research.md` |
| 2 | 262144-276724 | `Docs/researches/chunks/sources/base-system/coreutils/NEWS/chunk-8dc28c714c34-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8dc28c714c34-00001-of-00002`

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

### Chunk 2: `chunk-8dc28c714c34-00002-of-00002`

# Chunk Research: `sources/base-system/coreutils/NEWS` (chunk-8dc28c714c34-00002-of-00002)

## Scope
- Source file: `sources/base-system/coreutils/NEWS`
- Byte range analyzed: `262144-276724`
- Approximate line span in full file: `6333-6613`
- Analysis boundary notes:
  - Chunk starts mid-word (`"anges"`), so the first bullet entry is truncated and its full context is in the previous chunk.
  - Chunk includes the historical transition region from old coreutils entries into archived `fileutils` and `sh-utils` NEWS sections.
  - Chunk reaches end-of-file, including licensing text.

## High-Level Role Of This Chunk
This chunk is release-history documentation, not implementation code. It captures behavioral changes and CLI surface evolution across older versions (`4.5.4` down through `4.1.1`, then `sh-utils` `2.0.15` to `2.0a`) and explains compatibility/standards shifts (primarily POSIX). For repository research, it acts as a historical contract of expected utility behavior rather than executable logic.

## Visible APIs, Config, And Data

### User-facing command interfaces and options documented in this chunk
- `rm`
  - Behavior updates around recursion/cycle detection and prompting (`-r`, `-i`) across versions.
- `cp`
  - Option semantics and additions: `-r` vs `-R`, `-P`, `-H`, `-L`, `-p`, `--parents`, `--copy-contents`, `--preserve`, `--no-preserve`, `--reply`.
- `mv`
  - Prompt/overwrite behavior and `-u/-f` interaction fixes.
- `ln`
  - `--target-dir`, `-f --backup` diagnostics.
- `ls`
  - `--color`, `-F`, `-R`, `-g`, `-n`, `-H`, `--dereference-command-line`, `--author`, `--time-style`, `--full-time`.
- `du` / `df`
  - `--block-size` behaviors and notation changes, `-B`, `-D`, rounding behavior.
- `tail`
  - `-c` large-file support, `--sleep-interval` fractional support.
- `mkdir` / `rmdir`
  - `mkdir -p` deep path handling, `rmdir -p` with trailing slash.
- `printf`
  - `--` delimiter handling, hex escape parsing, unicode escape support.
- `od`
  - 8-byte formats (`x8`, `o8`, `u8`).
- `stty`
  - baud-rate and attribute portability fixes.
- `date`
  - parsing and standards behavior (`--iso-8601`, `--rfc-822`, relative date DST fixes).
- `nohup`
  - POSIX-conforming exit semantics and redirection behavior.
- `nice`
  - deprecation mention of `nice -NUM` in favor of `nice -n NUM` (with later reversion note in newer coreutils history).
- `uname`
  - added or renamed long options (`--hardware-platform`, `--operating-system`, `--kernel-version`, rename notes).
- `who`, `kill`, `expr`, `sleep`, `yes`, `factor`, `pathchk`, `touch`, `chmod`, `chown`, `stat`, `dd`, `nl`, `uniq`
  - multiple documented compatibility or correctness changes.

### Environment variables and formatting controls surfaced
- `TIME_STYLE`
  - Explicitly used to control `ls` timestamp rendering and POSIX/non-POSIX locale fallback.
- Block-size environment/argument formatting rules
  - Prefix `'` for thousands separators.
  - Suffix-only format (e.g., `K`) to append units to output.
  - SI vs IEC suffix conventions (`MB` decimal vs `MiB` binary) and legacy shorthand compatibility.
- Locale interactions
  - `LC_COLLATE` behavior called out for `uniq` and `expr`.

### Data/contracts present in this chunk
- Historical compatibility contracts (what behavior changed and when).
- Standards references (POSIX 1003.1-2001 alignment).
- Legacy package merge note:
  - coreutils formed from `textutils-2.1`, `fileutils-4.1.11`, `sh-utils-2.0.15`.
- Distribution license notice for NEWS text (GNU FDL 1.3+).

## Control Flow And Behavioral Progression (Document-Level)
Because this is a NEWS file, "control flow" is chronological and thematic rather than runtime execution:

1. Late coreutils patch series (`4.5.4` to `4.5.1`)
- Focuses on bug fixes and edge-case correctness (`rm`, `du`, `tail`, `nl`, `printf`, `od`, symlink handling).
- Extends output formatting controls (`--block-size` behavior and separators).

2. Archived `fileutils` stream (`4.1.11` down to `4.1.1`)
- Emphasizes standardization and option-semantics cleanup.
- Introduces/adjusts major interfaces (`stat`, `link/unlink`, expanded `cp`/`mv`/`ls` option sets, time-style framework).
- Captures security and robustness fixes (notably `rm` subversion hole fix and deep hierarchy handling).

3. Archived `sh-utils` stream (`2.0.15` down to `2.0a`)
- Concentrates on POSIX conformance and portability.
- Documents behavioral changes in `nohup`, `date`, `uname`, `who`, `sleep`, `expr`, and write-failure handling for multiple tools.

4. Terminal metadata section
- Ends with package lineage statement and document licensing.

## Dependencies And Platform Signals

### Standards and specification dependencies
- Repeated references to POSIX 1003.1-2001 indicate behavior is constrained by external standards.
- Some changes are explicitly tagged as standards-driven incompatibilities or deprecations.

### Platform/kernel dependencies called out
- Linux kernel behavior noted in `dd` (`lseek` behavior on tape devices up through older kernels).
- Hurd-specific behavior appears (`ls --author`, PATH_MAX portability mention).
- BSD/HPUX/Solaris/Ultrix/DOS portability fixes indicate broad OS support matrix pressures.

### Internal codebase coupling implied by the changelog
- The text references shared configuration/build framework unification across `fileutils`, `textutils`, and `sh-utils` (`lib/`, configure machinery).
- Indicates historically shared codepaths whose semantics were synchronized across utilities.

## Risks And Fragility Points
- Option semantic drift risk:
  - Same short flags changing semantics across releases (`cp -r`, legacy `touch` syntax, `uname` option renames) can break scripts spanning versions.
- Locale/time formatting risk:
  - `TIME_STYLE`, locale, and ISO/POSIX fallbacks may produce parser-sensitive output variation in automation.
- Unit/size interpretation risk:
  - SI/IEC block-size changes (`MB` vs `MiB`, trailing `B` meaning) can silently alter reported quantities and downstream calculations.
- Prompting/overwrite behavior risk:
  - `rm`/`mv` interactive behavior changes affect safety assumptions in TTY vs non-TTY contexts.
- Legacy notes without nearby full context:
  - Since chunk starts mid-entry and references earlier/later releases outside this slice, relying only on this chunk can misread chronology or compatibility windows.

## Unresolved Cross-Chunk References
- Truncated opening bullet:
  - The first visible line starts mid-word and belongs to an entry begun in the previous chunk; exact utility/topic header is unresolved here.
- Release-history continuity:
  - This slice references behavioral introductions/reversions tied to versions not fully described in this chunk (e.g., “introduced in …”, “reverted in coreutils 5.3.1”).
- Broader per-file context:
  - Complete interpretation of feature chronology for `sources/base-system/coreutils/NEWS` requires pairing with `chunk-8dc28c714c34-00001-of-00002`.

## Chunk-Only Conclusion
This chunk is a dense historical interface record: it documents how core command behaviors, option semantics, locale/output conventions, and standards compliance evolved across legacy utility packages that merged into coreutils. The most actionable research value is in identifying compatibility-sensitive flags (`cp`, `ls`, `df/du`, `date`, `nohup`, `uname`) and script fragility hotspots (locale, units, prompting, and deprecated syntax).
