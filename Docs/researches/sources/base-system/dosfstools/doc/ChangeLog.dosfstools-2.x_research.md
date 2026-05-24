# Research: sources/base-system/dosfstools/doc/ChangeLog.dosfstools-2.x

Source group: `group-001478-cb0e6d900f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dosfstools/doc/ANNOUNCE.mkdosfs`
- Purpose: Historical release announcement text for early `mkdosfs` versions (`0.2` to `0.3b`), documenting bug fixes and feature milestones.
- Important symbols/configuration: Version tags (`0.3`, `0.3a`, `0.3b`), notes on FAT sector allocation, DOS 3.3+ boot sector format support.
- Dependencies: Human-facing documentation only; no code/runtime dependency.
- Integration role: Release-history artifact that explains why FAT sizing and boot sector behavior changed in early tool evolution.
- Risks: Content is obsolete for modern behavior; easy to misread as current guarantees.
- Study notes: Useful for tracing historical FAT sizing edge cases and the introduction of boot-attempt message support.

## `sources/base-system/dosfstools/doc/ChangeLog.dosfsck`
- Purpose: Mini changelog from dosfsck version `0` to `1`.
- Important symbols/configuration: Mentions functions/files (`check.c:check_file`, `fat.c:set_fat`, `fat.c:reclaim_free`) and options (`-t`, `-w`, `-a`, `-r`, `-d`, `-u`).
- Dependencies: Tied to source modules `check.c`/`fat.c` and CLI option semantics.
- Integration role: Records initial correctness fixes (cluster handling, byte-order conversions) and repair-mode gating rules.
- Risks: Extremely terse; no context for exact bug triggers or backward compatibility.
- Study notes: Key early themes are FAT integrity correctness and safer option coupling for destructive operations.

## `sources/base-system/dosfstools/doc/ChangeLog.dosfstools-2.x`
- Purpose: Detailed versioned change history (`2.0`–`2.11`) for unified `mkdosfs` + `dosfsck`.
- Important symbols/configuration: FAT12/FAT16/FAT32 thresholds, options like `mkdosfs -h/-R/-b`, `dosfsck -n/-v/-a/-f`, architecture notes (alpha/ia64, big-endian), and large-filesystem handling (`>4GB`, `>2G` args).
- Dependencies: References many internal modules (`lfn.c`, `check.c`, `io.c`, headers, llseek/lseek behavior) and platform/compiler environment.
- Integration role: Canonical historical map of feature growth (FAT32, VFAT/LFN, Atari), portability fixes, and safety checks.
- Risks: Not a normative spec; behavior may differ from current code or distro patches.
- Study notes: Strong source for regression archaeology, especially around cluster math, LFN integrity, and 64-bit boundary bugs.

## `sources/base-system/dosfstools/doc/ChangeLog.mkdosfs`
- Purpose: Early standalone changelog for `mkdosfs` (`0.1`, `0.2`, later large-fs/bootsector improvements).
- Important symbols/configuration: Cluster-size selection algorithm, DOS 3.3+ extended boot sector, volume ID/label handling, boot-warning message behavior.
- Dependencies: Historical relationship to boot sector layout and FAT sizing logic.
- Integration role: Complements later unified 2.x changelog by capturing pre-merge `mkdosfs` evolution.
- Risks: Sparse and date-based; lacks patch-level detail.
- Study notes: Good reference point for when extended boot sector and metadata writing became first-class.

## `sources/base-system/dosfstools/doc/README.dosfsck`
- Purpose: Usage and cautionary README for early `dosfsck`, plus later FAT32/LFN support notes.
- Important symbols/configuration: Two-pass verification model, `-V` verification workflow, `-r` interactive repair, `-a` auto repair; FAT32 checks (backup boot sector/info sector), LFN parsing/repair.
- Dependencies: Explicit compile-time dependency on `dosfs` headers (`0.9+`).
- Integration role: Defines operational safety model and expected operator workflow before writing fixes.
- Risks: Contains ALPHA-era warnings and legacy contact info; some instructions may be superseded.
- Study notes: Crucial for understanding intended safety semantics: detect changes first, then apply with confirmed repair mode.

## `sources/base-system/dosfstools/doc/README.dosfstools-2.x`
- Purpose: Design/behavior notes for Atari-format support in both tools.
- Important symbols/configuration: `-A` toggles Atari vs DOS format, `-S` sector size, Atari-specific EOF/bad-cluster marks, boot-sector field interpretation differences, FAT12/16 selection rules on Atari.
- Dependencies: Platform-awareness (Atari/m68k), filesystem layout rules, filename character validation differences.
- Integration role: Explains cross-platform format branching and why checks differ between DOS and Atari semantics.
- Risks: Niche platform assumptions; easy to break compatibility if Atari branches are refactored without this context.
- Study notes: Treat as compatibility contract documentation for non-PC FAT variants.

## `sources/base-system/dosfstools/doc/README.mkdosfs`
- Purpose: Origin/context README for `mkdosfs`, with later FAT32 feature addendum.
- Important symbols/configuration: Lineage from `mke2fs`, FAT32 via `-F 32`, FAT32 options `-R` and `-b`, root directory as cluster chain on FAT32.
- Dependencies: Conceptual dependency on mke2fs-style framework and FAT format constraints.
- Integration role: Provides rationale for tool existence and documents major format-mode behaviors and a key FAT12/16 boundary bug fix.
- Risks: Mixes very old historical statements with newer addendum; readers must separate eras.
- Study notes: Helpful for understanding why FAT32 was initially opt-in and how FAT boundary ambiguity was mitigated.

## `sources/base-system/dosfstools/doc/TODO.dosfstools-2.x`
- Purpose: Deferred work list for `dosfsck`/`mkdosfs`.
- Important symbols/configuration: Proposed checks (`ctime <= mtime <= atime`), possible boot sector templating from `/etc/bootsect.dos`, read-only bad-sector test mode (`-t` without `-a/-r`).
- Dependencies: Would affect timestamp validation logic, boot sector generation path, and CLI behavior.
- Integration role: Captures unresolved design directions and caution around proprietary DOS boot code.
- Risks: TODO items may be abandoned or partially implemented; not evidence of current behavior.
- Study notes: Useful to identify historical intent and potential gaps when auditing current feature completeness.

