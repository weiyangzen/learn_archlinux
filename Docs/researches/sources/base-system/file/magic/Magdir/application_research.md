# Research: sources/base-system/file/magic/Magdir/application

Source group: `group-002055-b654d81bf732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/magic/Magdir/a2ml`
- **Purpose:** Detect A2ML Attested Markup Language documents and AI-manifest variants.
- **Important symbols/config:** Top-level anchors `@abstract:`, `agent-id:`, `manifest:`, `pedigree:`; secondary `search/512` checks for `@opaque(lang=` and `@refs:`; MIME `application/vnd.a2ml`; ext `a2ml`; reduced strength on weak heuristics.
- **Dependencies/integration:** Standalone rules; contributes a modern text-like format into global `file(1)` classification.
- **Risks:** Prefix-based matching can false-positive on unrelated plaintext; weakened rules (`!:strength -10`) may under-detect short/atypical files.
- **Study notes:** Good example of layered confidence (strong header rules + weaker semantic markers).

## FILE: `sources/base-system/file/magic/Magdir/acorn`
- **Purpose:** Recognize classic Acorn/RISC OS artifacts (chunk files, executables, draw/font/music, Digital Symphony).
- **Important symbols/config:** Magic constants for chunk format (`0xc3cbc6c5`), AIF SWI marker, `Draw`, `FONT\0/\1/\4`, `Maestro\r`, multiple Digital Symphony signatures with dynamic offsets.
- **Dependencies/integration:** Self-contained; uses nested offsets and `pstring` parsing for richer output.
- **Risks:** Legacy signatures may collide with random binary data; format variants outside documented PRM may be missed.
- **Study notes:** Demonstrates deep structural parsing in magic (version/type/voice/track/pattern extraction).

## FILE: `sources/base-system/file/magic/Magdir/adi`
- **Purpose:** Detect ADI DSP21k COFF objects.
- **Important symbols/config:** `leshort 0x521c`; flag decoding from offset 18 (`executable/static/relocatable/stripped`).
- **Dependencies/integration:** Minimal standalone COFF-family entry.
- **Risks:** Very short signature scope; could overlap with other little-endian COFF-like binaries.
- **Study notes:** Compact bitmask-based classification pattern.

## FILE: `sources/base-system/file/magic/Magdir/adventure`
- **Purpose:** Detect interactive fiction/game binaries (ALAN, Z-machine, Glulx, TADS2/3, ADRIFT).
- **Important symbols/config:** Strong Z-machine sanity chain (version bounds, checks, serial regex, boosted strength +40, MIME `application/x-zmachine`), Glulx `Glul`, TADS headers, ADRIFT triplet constants.
- **Dependencies/integration:** Notes cross-reference to `iff` for Quetzal/blorb; contributes several MIME types.
- **Risks:** Known collision note with some binaries; many legacy variants mean incomplete coverage risk.
- **Study notes:** Good reference for anti-false-positive gating in text-adjacent binary formats.

## FILE: `sources/base-system/file/magic/Magdir/aes`
- **Purpose:** Identify AES Crypt encrypted container files.
- **Important symbols/config:** Starts with `AES`; version routing via bytes at offsets 3/4; optional `CREATED_BY` tag extraction for v2+; MIME `application/x-aes-encrypted`; ext `aes`.
- **Dependencies/integration:** Standalone, no decryption, metadata-only parsing.
- **Risks:** Very short header (`AES`) is weak alone; format evolution may add tags not parsed.
- **Study notes:** Shows conditional parsing by format version and optional metadata tags.

## FILE: `sources/base-system/file/magic/Magdir/algol68`
- **Purpose:** Detect Algol 68 source text.
- **Important symbols/config:** Multiple heuristics (`search/8192 "(input,"`, regex for `PROC ... =`, `MODE`, `REF`, `FLEX*[`), funneling to named test `algol_68`; MIME `text/x-Algol68`; ext `a68`.
- **Dependencies/integration:** Uses named rule dispatch (`use algol_68`) to centralize final labeling.
- **Risks:** Keyword-based detection can misclassify other code/text containing similar tokens.
- **Study notes:** Illustrates language-source detection via multi-trigger heuristics.

## FILE: `sources/base-system/file/magic/Magdir/allegro`
- **Purpose:** Detect Allegro game datafiles.
- **Important symbols/config:** Three big-endian constants for packed/not packed/appended executable data variants.
- **Dependencies/integration:** Standalone.
- **Risks:** Minimal checks; potential collisions on small/random binaries.
- **Study notes:** Extremely lightweight signature set.

## FILE: `sources/base-system/file/magic/Magdir/alliant`
- **Purpose:** Detect Alliant FX a.out executables.
- **Important symbols/config:** Magic shorts `0420` and `0421`; flags for common library and stripped status.
- **Dependencies/integration:** Standalone legacy a.out family.
- **Risks:** File comments acknowledge possible endianness uncertainty; may misidentify if architecture assumptions are wrong.
- **Study notes:** Historical entry with explicit maintenance caveats.

## FILE: `sources/base-system/file/magic/Magdir/amanda`
- **Purpose:** Identify Amanda backup/tape header records.
- **Important symbols/config:** Prefix `AMANDA:`; branch on `TAPESTART DATE` vs `FILE`; emits DATE/unused text.
- **Dependencies/integration:** Standalone textual-structured backup metadata detection.
- **Risks:** Rigid spacing/field expectations can miss variant emitters.
- **Study notes:** Small but practical backup-ecosystem identifier.

## FILE: `sources/base-system/file/magic/Magdir/amigaos`
- **Purpose:** Broad Amiga ecosystem detector (executables, icons, modules, fonts, disk images, archives/scripts, AMOS, Crunch-Mania, etc.).
- **Important symbols/config:** Many signatures (`0x3fa/3f3/3e7`, Workbench icon `0xe310`, ADF `DOS` + mode byte, bitmap font IDs `0x0f00/0x0f02`, multiple module/tool signatures); named subrules `adf-rootblock`.
- **Dependencies/integration:** Extensive internal `use` chaining; relies on `FILE_BYTES_MAX` constraints in comments; sets MIME/ext for several subformats.
- **Risks:** Very large rule surface increases overlap risk; comments note size-limit-dependent behavior and known edge cases.
- **Study notes:** Key file for understanding complex multi-format dispatch and disk-image introspection.

## FILE: `sources/base-system/file/magic/Magdir/andrew`
- **Purpose:** Detect Andrew Toolkit/AUIS datastream documents.
- **Important symbols/config:** `\begindata{...` variants (`raster`, `text`, `table`, `figure`, `zip`) plus generic regex fallback; MIME `application/andrew-inset`; ext `raster`/`ez`.
- **Dependencies/integration:** Standalone textual container detector.
- **Risks:** Generic fallback regex can overmatch escaped text snippets.
- **Study notes:** Clean staged specificity with a generic catch-all.

## FILE: `sources/base-system/file/magic/Magdir/android`
- **Purpose:** Detect many Android-related binaries (DEX/DEY, bootimg, backup `.ab`, PIT, sparse img, binary XML/ABX, cryptfs, vdex/wdex, smali, ART profiles, ARSC, APK signing block).
- **Important symbols/config:** Rich signatures (`dex\nNN`, `ANDROID!`, sparse `0xed26ff3a`, AB header lines, ARSC `0x000c0002`, `APK Sig Block 42` at end); named subrule `PIT-entry`.
- **Dependencies/integration:** Integrates with `tar-file` via Android Backup payload inspection; overlaps conceptually with ZIP/APK logic in `archive`.
- **Risks:** Some rules are broad or heuristic (string searches in headers), can collide; Android format churn may outpace static signatures.
- **Study notes:** Central Android coverage file; useful for cross-file interactions with `archive` and general magic precedence.

## FILE: `sources/base-system/file/magic/Magdir/animation`
- **Purpose:** Large detector set for movie/audio/animation containers and codecs (QuickTime/ISO BMFF brands, MPEG streams, ADTS/AAC/LOAS, transport streams, FLI/FLC, many legacy/game formats, Live2D, etc.).
- **Important symbols/config:** `ftyp` brand matrix, extensive MPEG header decoding, many MIME/ext assignments (`mp4`, `3gpp`, `ts`, `m2ts`, `moc3`, `cmo3`, etc.), named subrule `bik`.
- **Dependencies/integration:** Heavy standalone matrix; shares conceptual territory with other media Magdir files.
- **Risks:** Massive breadth raises false-positive and maintenance risk; comments note known collisions and over-generic patterns.
- **Study notes:** High-value file for precedence tuning and signature quality tradeoffs.

## FILE: `sources/base-system/file/magic/Magdir/aout`
- **Purpose:** Detect generic little/big-endian a.out executables across older Unix platforms.
- **Important symbols/config:** Magic values `0407/0410/0413` in LE/BE forms; stripped and BSD/OS shared-lib byte hint.
- **Dependencies/integration:** Core legacy executable identification layer.
- **Risks:** Comments explicitly mention inability to reliably distinguish platform variants (BSD/OS vs NetBSD vs VAX/Sun/SGI).
- **Study notes:** Baseline architecture-agnostic a.out matcher.

## FILE: `sources/base-system/file/magic/Magdir/apache`
- **Purpose:** Detect Apache big-data formats (Avro, ORC, Arrow, Parquet, Hive RC, Hadoop Sequence).
- **Important symbols/config:** Simple magic strings (`Obj\001`, `ORC`, `ARROW1`, `PAR1`, `RCF`, `SEQ`); MIME/ext for Arrow and Parquet.
- **Dependencies/integration:** Standalone data-engineering format coverage.
- **Risks:** Minimal header checks; ORC note says key info is in footer (not inspected).
- **Study notes:** Modern data format support with intentionally shallow signatures.

## FILE: `sources/base-system/file/magic/Magdir/apl`
- **Purpose:** Detect APL workspace format.
- **Important symbols/config:** Single magic `long 0100554`.
- **Dependencies/integration:** Very small legacy rule.
- **Risks:** High collision potential due to very short/old signature.
- **Study notes:** Historical artifact; overlaps with similar APL/ar signatures elsewhere.

## FILE: `sources/base-system/file/magic/Magdir/apple`
- **Purpose:** Very broad Apple ecosystem detector (Apple II archives/images, Applesauce formats, Newton packages, AppleWorks/ClarisWorks, plist/bplist, typedstream, APM/driver maps, resource forks/dfont, APFS, DMG/sparse, CoreAudio, code-signing blobs, etc.).
- **Important symbols/config:** Many named subrules (`applesauce`, `applewoz`, `apple-apm`, `apple-rsr`, `apple-dfont`, `appleworks`), deep offset parsing, multiple MIME/ext mappings.
- **Dependencies/integration:** Major integration hub; internal `use` chains and cross-format precedence concerns.
- **Risks:** Very high complexity and overlap risk; several comments indicate FILE_BYTES_MAX limitations and known conflicts.
- **Study notes:** Critical file for understanding how `file(1)` handles heterogeneous historical + modern Apple formats.

## FILE: `sources/base-system/file/magic/Magdir/application`
- **Purpose:** Detect Pebble app bundles.
- **Important symbols/config:** Exact string `PBLAPP\0\0`.
- **Dependencies/integration:** Standalone.
- **Risks:** Minimal metadata; no MIME/ext declared.
- **Study notes:** Narrow single-format entry.

## FILE: `sources/base-system/file/magic/Magdir/applix`
- **Purpose:** Detect Applixware document families.
- **Important symbols/config:** Starts `*BEGIN`; subtype at offset 7 (`WORDS`, `GRAPHICS`, `RASTER`, `SPREADSHEETS`, `MACRO`, `BUILDER`).
- **Dependencies/integration:** Standalone.
- **Risks:** Plaintext-style signature may collide if text files mimic header.
- **Study notes:** Classic “container + subtype token” pattern.

## FILE: `sources/base-system/file/magic/Magdir/apt`
- **Purpose:** Identify APT package cache binaries across old/new formats and endianness/word-size variants.
- **Important symbols/config:** Base magic `0x98FE76DC` in 64/32-bit LE/BE forms; named helpers `apt-cache-64bit-be`, `apt-cache-32bit-be`, `apt-cache-be`; outputs dirty flag and package/version counts.
- **Dependencies/integration:** Uses `use` and endian inversion (`^name`) heavily.
- **Risks:** Multiple format branches are brittle if struct layout changes.
- **Study notes:** Strong example of portable binary-struct decoding via reusable named rules.

## FILE: `sources/base-system/file/magic/Magdir/archive`
- **Purpose:** Primary archive/compression mega-file: tar/cpio/ar/deb/zip/apk/jar/rar/lha/arj/zoo/xar and many niche formats.
- **Important symbols/config:** Extensive named subrules (`tar-file`, `tar-entry`, `apk_or_jar`, `lharc-file`, `ttcomp`, etc.), MIME/ext coverage, many false-positive guards and strength tweaks.
- **Dependencies/integration:** Central integration point; references many other format semantics (e.g., Android APK signing, tar-contained specializations).
- **Risks:** Very high collision/preference complexity; comments document numerous heuristics, exceptions, and size-limit issues.
- **Study notes:** Core file for understanding detection precedence, specialization routing, and practical signature hardening.

## FILE: `sources/base-system/file/magic/Magdir/aria`
- **Purpose:** Detect aria2 control (`.aria2`) files.
- **Important symbols/config:** Version check (`beshort 0x0001`), extension/infohash fields, dynamic offsets from infohash length, piece/total/upload lengths and bitfield info; MIME `application/x-aria`; ext `aria2`.
- **Dependencies/integration:** Named rule `aria`; standalone binary metadata parser.
- **Risks:** Heuristic exclusions for DEGAS/GEM indicate collision sensitivity.
- **Study notes:** Good dynamic-offset example with anti-collision gating.

## FILE: `sources/base-system/file/magic/Magdir/arm`
- **Purpose:** Detect ARM-family COFF machine types.
- **Important symbols/config:** Machine IDs (`0xaa64`, `0x01c0`, `0x01c2`, `0x01c4`, `0x3a64`, `0xa641`); validates `f_flags` mask; routes to shared `display-coff`; lowered strength.
- **Dependencies/integration:** Depends on external named rule `display-coff` (from COFF support elsewhere).
- **Risks:** Needs correct shared rule availability/order; low strength may lose to stronger competing signatures.
- **Study notes:** Architecture discriminator that delegates full formatting to common COFF logic.

## FILE: `sources/base-system/file/magic/Magdir/asf`
- **Purpose:** Detect Microsoft ASF and enumerate many ASF object GUID types.
- **Important symbols/config:** Root GUID `75B22630-...`; named GUID map `asf-name`; recursive object traversal via `asf-object`; partial stream-property parsing for audio/video media objects.
- **Dependencies/integration:** Uses recursive `use` to parse nested ASF objects.
- **Risks:** Recursive parsing depth/offset assumptions may be fragile on malformed files; many GUID labels but limited payload validation.
- **Study notes:** Strong example of GUID-driven binary container introspection.

## FILE: `sources/base-system/file/magic/Magdir/assembler`
- **Purpose:** Detect assembler source text.
- **Important symbols/config:** Regexes anchored near line start for directives (`.asciiz`, `.byte`, `.even`, `.globl`, `.text`, `.file`, `.type`); MIME `text/x-asm`.
- **Dependencies/integration:** Standalone textual heuristic.
- **Risks:** Can classify non-assembly files containing directive-like lines.
- **Study notes:** Simple keyword-trigger language detector.

## FILE: `sources/base-system/file/magic/Magdir/asterix`
- **Purpose:** Detect Aster*x office documents (legacy suite).
- **Important symbols/config:** Signatures `*STA` with subtype tokens, plus version-2 marker `2278` and type byte at offset 29.
- **Dependencies/integration:** Standalone.
- **Risks:** Sparse and old signatures; likely low real-world test coverage.
- **Study notes:** Another legacy office-family classifier similar to Applix patterns.

## FILE: `sources/base-system/file/magic/Magdir/atari`
- **Purpose:** Detect Atari TOS/EmuTOS ROM images and annotate version/date/locale/hardware capabilities.
- **Important symbols/config:** OSHEADER jump checks, named rules `atari-tos-versions` and `atari-tos-rom`, extensive version table and locale decoding (including Kaos/EmuTOS specifics), extended header `OSXH`.
- **Dependencies/integration:** Internal `use` chaining with many fixed offsets.
- **Risks:** Large offset-dependent locale heuristics may fail on patched/custom ROMs; language inference partly content-based.
- **Study notes:** High-detail ROM metadata extraction; valuable for firmware-identification workflows.

## FILE: `sources/base-system/file/magic/Magdir/att3b`
- **Purpose:** Detect AT&T WE32000/3B COFF binaries and 3b2 core files.
- **Important symbols/config:** COFF magics `0560/0561`; flag decoding for object/executable/paging/MAU requirements; optional version; core signature `\000\004\036\212\200`.
- **Dependencies/integration:** Standalone COFF-variant rules; comments preserve disabled 3B20 entries due to conflicts.
- **Risks:** Some entries intentionally commented out due to clashes (e.g., SCCS); legacy platform specificity.
- **Study notes:** Useful for historical Unix binary archaeology and COFF flag interpretation.

