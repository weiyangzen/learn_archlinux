# Research: sources/base-system/file/magic/Magdir/creativeassembly

Source group: `group-002056-ba6b680050ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/file/magic/Magdir/audio`
- **Purpose:** Very broad detector set for audio/music-related binaries: classic PCM containers, tracker modules, ringtone/game music, lossless codecs, console audio dumps, playlists.
- **Important symbols/config:** Heavy use of endian-aware primitives (`belong`, `lelong`), deep continuation chains, and reusable named blocks (`portable_sound_format`, Nintendo `*-fields` helpers); many `!:mime`/`!:ext` assignments.
- **Dependencies/integration role:** Core `file(1)` audio identification surface; integrates with other Magdir entries via `use`, `indirect`, and shared generic rules.
- **Risks + study notes:** High collision risk from short magics and legacy formats; some comments mark uncertainty/untested logic. Prioritize validating endian branches, dynamic-offset reads, and MIME correctness for modern tooling.

### `sources/base-system/file/magic/Magdir/avm`
- **Purpose:** Detects FRITZ!Box router config backup exports.
- **Important symbols/config:** Starts with fixed header, then `search` offsets for `FirmwareVersion=`, `OEM=`, `Language=`, date/cfg markers; sets `application/x-avm-export`.
- **Dependencies/integration role:** Narrow vendor-specific config classifier in networking/system config domain.
- **Risks + study notes:** Text-layout assumptions (line offsets/windows) may fail on newer firmware formats; verify against newer exports.

### `sources/base-system/file/magic/Magdir/basis`
- **Purpose:** Identifies BBx/Pro5 business-basic files and subtypes.
- **Important symbols/config:** Signature `<<bbx>>` plus subtype byte at offset 7 (indexed/serial/keyed/program/mkeyed), optional sort/mkey markers.
- **Dependencies/integration role:** Legacy business data/program detection.
- **Risks + study notes:** Minimal structural validation beyond early bytes; subtype handling is straightforward to regression-test with crafted fixtures.

### `sources/base-system/file/magic/Magdir/beetle`
- **Purpose:** Detects Beetle VM object modules.
- **Important symbols/config:** Single magic `BEETLE\0`.
- **Dependencies/integration role:** Isolated niche VM format recognizer.
- **Risks + study notes:** Very low complexity; only collision risk from short literal.

### `sources/base-system/file/magic/Magdir/ber`
- **Purpose:** Detects BER-encoded GSMA roaming/clearing files (TAP, RAP, NRT).
- **Important symbols/config:** Byte/tag searches for ASN.1 BER tag sequences and version/release blocks; emits protocol/versioned labels.
- **Dependencies/integration role:** Telecom CDR exchange classification.
- **Risks + study notes:** BER length/tag variability can break offset-limited `search`; validate against multiple TD revision samples.

### `sources/base-system/file/magic/Magdir/bflt`
- **Purpose:** Detects uClinux `bFLT` executables.
- **Important symbols/config:** Magic `bFLT`, version, and flag bits (ram/gotpic/gzip/gzdata).
- **Dependencies/integration role:** Embedded Linux executable identification.
- **Risks + study notes:** Small and stable; confirm flag semantics against modern loaders.

### `sources/base-system/file/magic/Magdir/bgcode`
- **Purpose:** Detects Binary G-code (`bgcode`/`bgc`).
- **Important symbols/config:** Magic `GCDE`, version, checksum mode switch.
- **Dependencies/integration role:** 3D-print workflow artifact recognition.
- **Risks + study notes:** Young format; likely to evolve—watch version compatibility and checksum enum expansion.

### `sources/base-system/file/magic/Magdir/bhl`
- **Purpose:** Detects BlockHashLoc recovery info files.
- **Important symbols/config:** Signature `BlockHashLoc\x1a`, version byte, extension hint.
- **Dependencies/integration role:** Forensics/recovery metadata classifier.
- **Risks + study notes:** Minimal parser; easy to keep stable.

### `sources/base-system/file/magic/Magdir/bioinformatics`
- **Purpose:** Detects genomics/bioinformatics formats (BGZF, BAM/BAI/BCF/CRAM, TBI, VCF, SAM).
- **Important symbols/config:** Mix of binary magic + structured header checks + regex for SAM; comments note `file -z` for compressed payload cases.
- **Dependencies/integration role:** Critical in bio pipelines where extensionless data is common.
- **Risks + study notes:** Regex-heavy SAM detection can false-positive on tabular text; compressed-container assumptions should be tested with truncated/corrupt inputs.

### `sources/base-system/file/magic/Magdir/biosig`
- **Purpose:** Signature collection for biomedical signal file formats.
- **Important symbols/config:** Many fixed headers for EEG/ECG/recording systems; assigns numerous `biosig/*` MIME-like labels.
- **Dependencies/integration role:** Domain-specific detector pack for medical research datasets.
- **Risks + study notes:** Many vendor formats with sparse structural validation; confirm MIME interoperability since `biosig/*` is nonstandard.

### `sources/base-system/file/magic/Magdir/blackberry`
- **Purpose:** Detects BlackBerry RIM ETP files.
- **Important symbols/config:** Multi-offset numeric checks and trailing string extraction.
- **Dependencies/integration role:** Legacy mobile enterprise data detection.
- **Risks + study notes:** Weakly documented rule; validate endianness/octals and sample coverage.

### `sources/base-system/file/magic/Magdir/blcr`
- **Purpose:** Detects BLCR checkpoint context files.
- **Important symbols/config:** Separate little-/big-endian signatures, architecture ID mapping, version print.
- **Dependencies/integration role:** HPC checkpoint artifact classification.
- **Risks + study notes:** Good architecture coverage for legacy targets; comments indicate optional `search` enrichments not enabled.

### `sources/base-system/file/magic/Magdir/blender`
- **Purpose:** Detects Blender `.blend` and embedded BPython scripts.
- **Important symbols/config:** Handles pre-v5 vs v5+ layout, 32/64-bit markers, endianness, `GLOB` subversion locations.
- **Dependencies/integration role:** DCC asset pipeline detection.
- **Risks + study notes:** Offset logic is version-sensitive; keep aligned with Blender format changes.

### `sources/base-system/file/magic/Magdir/blit`
- **Purpose:** Detects legacy 68K Blit executables.
- **Important symbols/config:** Old a.out-like magic values incl. VAX-order variants; comments document known conflicts.
- **Dependencies/integration role:** Historical UNIX binary recognition.
- **Risks + study notes:** High false-positive risk; existing TODO suggests tighter keyword/structure gating.

### `sources/base-system/file/magic/Magdir/bm`
- **Purpose:** Detects “Birtual Machine” files.
- **Important symbols/config:** Magic `bm\001\244`, version/program/memory size fields.
- **Dependencies/integration role:** Niche VM format classifier.
- **Risks + study notes:** Straightforward; validate sizes for sanity if extending.

### `sources/base-system/file/magic/Magdir/bout`
- **Purpose:** Detects i960 `b.out` objects and archives.
- **Important symbols/config:** Object magic `0x10d`, archive marker `!<bout>`, optional `__.SYMDEF`.
- **Dependencies/integration role:** Legacy toolchain object/archive identification.
- **Risks + study notes:** Small stable ruleset.

### `sources/base-system/file/magic/Magdir/bsdi`
- **Purpose:** Detects BSD/OS executable/object variants (i386 + SPARC a.out family).
- **Important symbols/config:** Magic masks, dynamic/static/shared-lib hints, stripped/shared flags.
- **Dependencies/integration role:** OS-specific binary typing where generic a.out rules overlap.
- **Risks + study notes:** Overlap with SunOS/a.out families; ordering and mask precision are critical.

### `sources/base-system/file/magic/Magdir/bsi`
- **Purpose:** Detects Chiasmus encrypted data and key files.
- **Important symbols/config:** `XIA1\r` data, `XIS` key marker, extension hints.
- **Dependencies/integration role:** Crypto payload classification.
- **Risks + study notes:** Very short key magic (`XIS`) can collide in arbitrary text/binary.

### `sources/base-system/file/magic/Magdir/btsnoop`
- **Purpose:** Detects Bluetooth BTSnoop logs.
- **Important symbols/config:** Header `btsnoop\0`, version and encapsulation type map.
- **Dependencies/integration role:** Bluetooth capture forensics/diagnostics.
- **Risks + study notes:** Good structural base; add newer encapsulation enums if needed.

### `sources/base-system/file/magic/Magdir/burp`
- **Purpose:** Detects Burp project save files.
- **Important symbols/config:** Single 64-bit big-endian magic constant.
- **Dependencies/integration role:** Security tooling artifact detection.
- **Risks + study notes:** Version unknown in comments; update when formal spec appears.

### `sources/base-system/file/magic/Magdir/bytecode`
- **Purpose:** Detects multiple VM bytecode formats (NekoVM, Resilient Logic, Guile, Racket, MoarVM).
- **Important symbols/config:** Mixed string/magic checks, endian annotations, version extraction, MIME/ext mapping.
- **Dependencies/integration role:** Language runtime artifact typing.
- **Risks + study notes:** Racket/Guile rules rely on textual framing and may need refresh as runtimes evolve.

### `sources/base-system/file/magic/Magdir/c-lang`
- **Purpose:** Heuristic source-text detection for C family plus Typst and cscope DB.
- **Important symbols/config:** Regex/search rules with tuned `!:strength` to resolve conflicts (HTML/PHP/C++).
- **Dependencies/integration role:** Core language classification for plain-text files without extension.
- **Risks + study notes:** Heuristic overlap is intrinsic; test ambiguous snippets (C vs C++ vs Obj-C vs Typst vs PHP).

### `sources/base-system/file/magic/Magdir/c64`
- **Purpose:** Large Commodore ecosystem detector set (disk/tape/cart images, BASIC/PRG, trackers, archives).
- **Important symbols/config:** Extensive `name`/`use` subroutines (`c64-prg`, `basic-line`, etc.), offset arithmetic, platform-specific start addresses and token parsing.
- **Dependencies/integration role:** Retro-computing formats with deep metadata extraction.
- **Risks + study notes:** Most complex file in group; high collision management burden and many guarded exceptions. Prioritize regression corpus by platform (C64/C128/PET/VIC/C16).

### `sources/base-system/file/magic/Magdir/cad`
- **Purpose:** Broad CAD/3D model detection (DGN/CIT, DWG/DXF, 3DS, glTF/FBX/PLY, VRML/X3D/COLLADA/3MF/AMF, etc.).
- **Important symbols/config:** Mixed binary and text/XML probes, many release-code maps (DWG `ACxxxx`), reusable `ingr-image` rule.
- **Dependencies/integration role:** Central CAD/media model classifier across legacy and modern formats.
- **Risks + study notes:** Very broad scope with potential cross-domain collisions; keep version-code tables current and verify XML rules against generic XML detectors.

### `sources/base-system/file/magic/Magdir/cafebabe`
- **Purpose:** Disambiguates `0xCAFEBABE` between Mach-O universal binaries and Java class files; also pack200.
- **Important symbols/config:** Architecture-count heuristic at offset 4, Mach-O helper rules, Java major-version map up to SE 26.
- **Dependencies/integration role:** Critical collision resolver between major ecosystems.
- **Risks + study notes:** Heuristic boundary must track Mach-O arch-count evolution; Java version table needs periodic updates.

### `sources/base-system/file/magic/Magdir/cbor`
- **Purpose:** Detects CBOR container with self-describe tag.
- **Important symbols/config:** Magic `d9 d9 f7` and first-item major-type hints.
- **Dependencies/integration role:** Structured binary data format identification.
- **Risks + study notes:** Only tagged CBOR is detected; untagged CBOR payloads will be missed by design.

### `sources/base-system/file/magic/Magdir/ccf`
- **Purpose:** Detects Philips Pronto CCF remote-control exchange files.
- **Important symbols/config:** Signature at offset 8 and `CCF\0` at offset 32.
- **Dependencies/integration role:** Home automation/IR config artifact typing.
- **Risks + study notes:** Relies on fixed offsets; validate against variant generators.

### `sources/base-system/file/magic/Magdir/cddb`
- **Purpose:** Detects CDDB text data files.
- **Important symbols/config:** One-line search for `# xmcd`.
- **Dependencies/integration role:** Legacy CD metadata text detection.
- **Risks + study notes:** Text marker is simple; possible accidental matches in comments/docs.

### `sources/base-system/file/magic/Magdir/chord`
- **Purpose:** Detects Chord typesetting input and PowerTab tablature files.
- **Important symbols/config:** `{title` heuristic plus explicit `ptab` v3/v4 magic.
- **Dependencies/integration role:** Music notation/tab file identification.
- **Risks + study notes:** Chord rule is intentionally loose; consider anchoring if false positives appear.

### `sources/base-system/file/magic/Magdir/cisco`
- **Purpose:** Detects Cisco IOS microcode and `MZIP` compressed data.
- **Important symbols/config:** Masked microcode IDs, optional target string, `MZIP` version/entry point.
- **Dependencies/integration role:** Network firmware artifact classification.
- **Risks + study notes:** Microcode signatures overlap with some CPU formats per comment; ordering remains important.

### `sources/base-system/file/magic/Magdir/citrus`
- **Purpose:** Detects Citrus locale declaration binaries for LC_* categories.
- **Important symbols/config:** Distinct fixed 6-byte tags (`RuneCT`, `CtrsME`, etc.).
- **Dependencies/integration role:** libc locale artifact identification.
- **Risks + study notes:** Low complexity/low risk.

### `sources/base-system/file/magic/Magdir/clarion`
- **Purpose:** Detects Clarion developer data/memo/help files.
- **Important symbols/config:** Data-file signature with attribute bit flags (locked/encrypted/compressed/etc.) and record count.
- **Dependencies/integration role:** Legacy database/application format detection.
- **Risks + study notes:** “Key/Index files” are undocumented and uncovered.

### `sources/base-system/file/magic/Magdir/claris`
- **Purpose:** Detects select ClarisWorks-related artifacts (clip art, palette, dictionary).
- **Important symbols/config:** PICT-like offset checks for clip art; separate small signatures for `.plt`/dictionary.
- **Dependencies/integration role:** Legacy Apple productivity file detection.
- **Risks + study notes:** Comments note uncertainty and sparse samples; treat as heuristic-heavy and test with Mac PICT collisions.

### `sources/base-system/file/magic/Magdir/clipper`
- **Purpose:** Detects Intergraph Clipper COFF executables and flags.
- **Important symbols/config:** Two primary magics (`0575`, `0577`) with multiple mode/version/CPU option fields.
- **Dependencies/integration role:** Vendor-specific COFF specialization alongside generic COFF handling.
- **Risks + study notes:** Historical syntax migration notes indicate prior ambiguity; keep bitmask behavior verified.

### `sources/base-system/file/magic/Magdir/clojure`
- **Purpose:** Detects Clojure scripts/modules.
- **Important symbols/config:** Shebang variants for `clj`/`clojure` and regex for `(ns ...)` / `(defn...)`.
- **Dependencies/integration role:** Lisp-family source identification in text workflows.
- **Risks + study notes:** Regex scope is narrow; unusual reader macros or alternative entry forms may be missed.

### `sources/base-system/file/magic/Magdir/coff`
- **Purpose:** Generic and broad COFF/PE-COFF/TE detection with CPU decoding and metadata reporting.
- **Important symbols/config:** Reusable `display-coff-processor`, `display-coff`, subsystem maps; many machine IDs, flags, section summaries.
- **Dependencies/integration role:** Core executable/object classifier across many platforms; foundational for other Magdir interactions.
- **Risks + study notes:** Extremely overlap-prone domain; ordering and guard checks are essential to avoid false positives against random binaries/fonts/data blobs.

### `sources/base-system/file/magic/Magdir/commands`
- **Purpose:** Detects scripts and command-like text/binary artifacts (shells, awk/lua, PHP, execline, typelibs, etc.).
- **Important symbols/config:** Many shebang variants plus content signatures (`<?php`, PHAR trailer, test-file patterns).
- **Dependencies/integration role:** Primary interpreter-script classifier.
- **Risks + study notes:** Shebang path diversity and whitespace variants are endless; maintainers should prefer targeted additions over broad regex.

### `sources/base-system/file/magic/Magdir/communications`
- **Purpose:** Detects TTCN Abstract Test Suites and MSC files.
- **Important symbols/config:** Simple line-start tokens (`$Suite`, `mscdocument`, `msc`, `submsc`).
- **Dependencies/integration role:** Protocol-testing document identification.
- **Risks + study notes:** Lightweight textual heuristics; small false-positive surface.

### `sources/base-system/file/magic/Magdir/compress`
- **Purpose:** Large compression-format detector set (gzip, bzip2, xz, zstd, lz4, lzip, snappy, zlib, many legacy formats).
- **Important symbols/config:** Extensive signature map, helper subrules (`gzip-info`, `zstd-dictionary-id`, `lzma`), and many MIME/ext outputs.
- **Dependencies/integration role:** Core compression typing used across the whole magic database.
- **Risks + study notes:** High complexity + overloaded signatures (`CISO`, ORA variants, gz payload heuristics). Regression tests should focus on collision hotspots and trailing-offset logic.

### `sources/base-system/file/magic/Magdir/console`
- **Purpose:** Massive console ROM/disc/save/patch format detection across Nintendo/Sega/Sony/Microsoft/Atari/etc.
- **Important symbols/config:** Many reusable named blocks for headers (NES/GB/SMS/Wii/3DS/Xbox/etc.), deep offset checks, region/version metadata decoding.
- **Dependencies/integration role:** Principal game/ROM identification module with broad ecosystem coverage.
- **Risks + study notes:** Very high rule interaction risk due many partial/header-only checks; maintain with platform-specific fixture suites and verify compressed-container branches (CISO/WBFS/WIA/RVZ).

### `sources/base-system/file/magic/Magdir/convex`
- **Purpose:** Detects Convex object/executable/core/checkpoint and dump formats.
- **Important symbols/config:** Classic magic values plus flag bit decoding for CPU mode/paging/fpmode.
- **Dependencies/integration role:** Legacy proprietary UNIX binary support.
- **Risks + study notes:** Obsolete but intricate bit semantics; comments capture historical ambiguity worth preserving.

### `sources/base-system/file/magic/Magdir/coverage`
- **Purpose:** Detects coverage/profiling artifacts from GCC, LLVM, LCOV, GCOV.
- **Important symbols/config:** Endian-aware magic for gcno/gcda/profraw/profdata; text markers for LCOV/GCOV.
- **Dependencies/integration role:** CI/toolchain diagnostics artifact typing.
- **Risks + study notes:** Version-byte parsing is minimal; ensure new compiler versions remain compatible.

### `sources/base-system/file/magic/Magdir/cracklib`
- **Purpose:** Detects Cracklib password index files.
- **Important symbols/config:** `pwV1` magic in LE/BE plus “64-bit” variant via embedded search.
- **Dependencies/integration role:** Security dictionary/index format recognition.
- **Risks + study notes:** Search-based 64-bit check can be brittle on truncated data.

### `sources/base-system/file/magic/Magdir/creativeassembly`
- **Purpose:** Detects Creative Assembly PFH4/PFH5 archives.
- **Important symbols/config:** Versioned magics, PFH5 archive-type/encryption/timestamp/header flags, file count.
- **Dependencies/integration role:** Game modding/archive ecosystem support (Total War family).
- **Risks + study notes:** Flag interpretation depends on community docs; verify against newer game generations.

### `sources/base-system/file/magic/Magdir/crypto`
- **Purpose:** Detects crypto-related binary formats (Bitcoin block files, LevelDB table tail marker, scrypt, age).
- **Important symbols/config:** Bitcoin block/reverse-block parsing with txcount varint; age recipient parsing; scrypt params.
- **Dependencies/integration role:** Security/blockchain artifact identification.
- **Risks + study notes:** Bitcoin parser assumes specific framing; partial files or alt-network magic values are out of scope.

### `sources/base-system/file/magic/Magdir/ctags`
- **Purpose:** Detects Exuberant Ctags files.
- **Important symbols/config:** Search for `!_TAG` marker.
- **Dependencies/integration role:** Developer tooling metadata detection.
- **Risks + study notes:** Minimal and stable.

### `sources/base-system/file/magic/Magdir/ctf`
- **Purpose:** Detects Common Trace Format data and metadata.
- **Important symbols/config:** LE/BE magics for packetized trace/metadata; plain-text metadata marker with boosted strength.
- **Dependencies/integration role:** Tracing/observability artifact recognition.
- **Risks + study notes:** Strength tweak intentionally beats C source detection; keep this interaction in mind.

### `sources/base-system/file/magic/Magdir/cubemap`
- **Purpose:** Detects map files for specific FPS engines (AssaultCube, Cube/Cube2, Blood Frontier/Red Eclipse).
- **Important symbols/config:** Simple leading tags (`ACMP`, `CUBE`, `MAPZ)`).
- **Dependencies/integration role:** Game content map identification.
- **Risks + study notes:** Straight signatures; low maintenance.

### `sources/base-system/file/magic/Magdir/cups`
- **Purpose:** Detects CUPS raster files (v1/v2/v3, BE/LE) and prints print-geometry/color metadata.
- **Important symbols/config:** Endian split via `RaS`/`SaR`, shared `cups-le` detail block, many raster header fields.
- **Dependencies/integration role:** Print pipeline raster artifact detection.
- **Risks + study notes:** Field decoding assumes canonical header offsets; confirm against newer CUPS spec revisions.

### `sources/base-system/file/magic/Magdir/dact`
- **Purpose:** Detects DACT compressed data.
- **Important symbols/config:** Magic `0x444354C3`, version/block-size/original-size fields.
- **Dependencies/integration role:** Legacy compression-format support.
- **Risks + study notes:** Simple detector; verify integer endianness assumptions with real samples.

