# Research: sources/base-system/file/magic/Magdir/hitachi-sh

Source group: `group-002058-83a1d3d1bc50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/magic/Magdir/games`
- **Purpose:** Very large `file(1)` ruleset for game-related assets/saves/replays/packages across many engines (id Tech, Doom, Build, Warcraft III, SGF, Unreal, GTA eras, Wwise, Panda3D, RPG Maker, etc.).
- **Important symbols/config:** Strong magic strings/ints (`IDP2`, `IBSP`, `IWAD/PWAD`, `KenSilverman`, `GG`-style engine markers, `EFI`-like engine-specific tags), plus named subrules `upk_header` and `wwise_bkhd` for deeper decode. Uses `!:ext` and `!:mime` in many entries.
- **Dependencies:** Relies on `file` operators (`use`, endian-aware numeric types, masks, regex/search windows, continuation offsets) and internal named-rule reuse.
- **Integration role:** Broad coverage module in Magdir that turns many otherwise-generic binaries into precise game format identifications with version/game hints.
- **Risks:** Collision risk from weak signatures/search windows, stale game-version mapping tables (notably Unreal/GTA), duplicated SGF logic, and maintenance burden due to sheer size/scope.
- **Study notes:** Prioritize understanding continuation levels and offset arithmetic in Unreal/GTA blocks; these are the most structurally complex parts.

## FILE: `sources/base-system/file/magic/Magdir/gcc`
- **Purpose:** Detect GCC precompiled header files.
- **Important symbols/config:** Root magic `gpch`; version encoded as three raw bytes; language discriminator byte at offset 4 (`C`, `o`, `+`, `O`).
- **Dependencies:** Pure local rules, no subrule reuse.
- **Integration role:** Gives `file` output useful compiler artifact context (PCH version + language family).
- **Risks:** Narrow format assumptions (3-byte non-NUL version); may miss newer/variant GCC encodings.
- **Study notes:** Good small example of byte-by-byte formatted output via chained continuations.

## FILE: `sources/base-system/file/magic/Magdir/gconv`
- **Purpose:** Detect glibc `iconv`/`gconv` module cache files.
- **Important symbols/config:** Single LE magic `0x20010324` (from `GCONVCACHE_MAGIC`).
- **Dependencies:** Tied conceptually to glibc iconv internals; no other Magdir linkage.
- **Integration role:** Prevents cache blobs from being reported as generic data.
- **Risks:** Single-magic detection only; no version/detail validation.
- **Study notes:** Minimal, high-confidence classifier.

## FILE: `sources/base-system/file/magic/Magdir/gentoo`
- **Purpose:** Detect Gentoo ecosystem artifacts (Manifest GLEP 74, ebuild/eclass, metadata XML, GPKG GLEP 78).
- **Important symbols/config:** Named subrule `gentoo-manifest`; fast tag prechecks (`AUX`, `DATA`, etc.); PGP-signed Manifest handling; `EAPI=` search for ebuild; tar header + `/gpkg-1` and compression/sig probing for GPKG.
- **Dependencies:** Uses `use`, regex validation, tar-structure assumptions, and mime/ext assignments.
- **Integration role:** Distribution-specific enrichment so package-tree files are semantically identified.
- **Risks:** Heuristic ebuild detection can false-positive on shell-like files; GPKG logic assumes strict archive layout.
- **Study notes:** Good model for layered detection: cheap prefilter -> strict regex -> richer metadata extraction.

## FILE: `sources/base-system/file/magic/Magdir/geo`
- **Purpose:** Geospatial/oceanographic/scientific format detection (ADCP, sonar, lidar, metadata, point clouds, FlatGeobuf).
- **Important symbols/config:** Many instrument-specific headers (`GSF-v`, `LASF`, `DSBB`, `LADS` markers, etc.); GeoSwath block has extensive field extraction and anti-false-positive checks.
- **Dependencies:** External format docs are referenced in comments; heavy use of endian/masked numeric checks.
- **Integration role:** Enables `file` to identify specialized marine/GIS datasets beyond generic binary/text.
- **Risks:** Some signatures historically overbroad (comments acknowledge ETL collisions); vendor format drift likely.
- **Study notes:** GeoSwath section is a key case study in balancing specificity vs collision avoidance.

## FILE: `sources/base-system/file/magic/Magdir/geos`
- **Purpose:** Detect GEOS system/application file types.
- **Important symbols/config:** Primary magic `0xc745c153`; subtype byte at offset 40 (executable/VMFile/etc.); alternate “PRG formatted GEOS file” signature with type codes.
- **Dependencies:** Standalone rules.
- **Integration role:** Legacy/embedded OS support in `file` output.
- **Risks:** Sparse validation may mislabel random binaries with matching header.
- **Study notes:** Useful for understanding enum-style branching from one header.

## FILE: `sources/base-system/file/magic/Magdir/gguf`
- **Purpose:** Detect GGUF model files and print key model metadata.
- **Important symbols/config:** `GGUF` magic, version, tensor/metadata counts, targeted `search` for `general.architecture`, `general.name`, and common model fields (`block_count`, `context_length`, `embedding_length`).
- **Dependencies:** Uses 64-bit integer parsing and bounded search windows.
- **Integration role:** Modern ML artifact recognition in Magdir.
- **Risks:** Metadata-key location assumptions (`search/256` / `search/512`) may fail on files with different layout/order.
- **Study notes:** Good example of structured metadata extraction without full parser semantics.

## FILE: `sources/base-system/file/magic/Magdir/gimp`
- **Purpose:** Detect GIMP-related formats (gradients, palettes, XCF, patterns, brushes, animated brushes, curves).
- **Important symbols/config:** Text headers (`GIMP Gradient`, `GIMP Palette`, curve marker), binary markers (`gimp xcf`, `GPAT`, `GIMP` at offset 20), and dimension/type extraction for XCF.
- **Dependencies:** Mix of text and binary checks; sets `mime`/`ext`.
- **Integration role:** Improves graphics workflow tooling by distinguishing GIMP-specific assets.
- **Risks:** Some formats rely on short signatures and may collide in malformed data.
- **Study notes:** XCF block is the most informative (version + dimensions + color mode).

## FILE: `sources/base-system/file/magic/Magdir/git`
- **Purpose:** Detect loose Git object payloads.
- **Important symbols/config:** Prefixes `blob `, `tree `, `commit ` followed by hash-like regex.
- **Dependencies:** Assumes textual loose-object form after decompression path used by `file`.
- **Integration role:** Helps inspect repo internals/artifacts quickly.
- **Risks:** Very permissive regex could match contrived plain text.
- **Study notes:** Minimal and intentionally simple.

## FILE: `sources/base-system/file/magic/Magdir/glibc`
- **Purpose:** Detect glibc locale category binary files.
- **Important symbols/config:** Distinct 32-bit magics per locale class (`LC_CTYPE`, `LC_TIME`, etc.).
- **Dependencies:** Matches constants from glibc locale internals.
- **Integration role:** Differentiates locale binaries from generic data.
- **Risks:** No deeper structure checks/version checks.
- **Study notes:** Straight mapping table; easy to audit.

## FILE: `sources/base-system/file/magic/Magdir/gnome`
- **Purpose:** Detect GNOME/Glib ecosystem binaries (keyring, gtktalog, GStreamer registry, GVDB, GObject Introspection DB).
- **Important symbols/config:** Complex keyring chain with crypto/hash type and pstring handling; magic values like `0xc0def00d`, `GVariant`, `GOBJ\nMETADATA...`.
- **Dependencies:** Heavy continuation logic; endian-aware dates and length-guard checks.
- **Integration role:** Desktop stack artifact identification.
- **Risks:** Deep continuation paths are hard to maintain; partial/corrupt files may produce misleading partial descriptions.
- **Study notes:** Keyring block is a good advanced example of defensive parsing in magic language.

## FILE: `sources/base-system/file/magic/Magdir/gnu`
- **Purpose:** GNU toolchain/runtime formats: gettext `.mo/.gmo`, GnuPG artifacts, locate DB, PO text catalogs.
- **Important symbols/config:** Dual-endian gettext magics; rich revision/message extraction; GPG trust DB/encrypted data signatures; `\0LOCATE`; PO text detection via `msgid/msgstr`.
- **Dependencies:** Depends on many endian branches and offset-indirection patterns.
- **Integration role:** Core userland file typing for i18n and crypto tooling.
- **Risks:** Complex gettext parsing can be fragile; some signatures intentionally broad (PO search) and rely on strength tuning.
- **Study notes:** Compare little-endian vs big-endian gettext branches; asymmetry is explicitly noted in comments/TODO.

## FILE: `sources/base-system/file/magic/Magdir/gnumeric`
- **Purpose:** Detect Gnumeric spreadsheet files.
- **Important symbols/config:** XML marker `<gmr:Workbook` at offset 39; mime set to `application/x-gnumeric`.
- **Dependencies:** Assumes decompressed view (`file -z` caveat in comments).
- **Integration role:** Lightweight office-format recognition.
- **Risks:** Offset-dependent detection is brittle if container/compression/layout differs.
- **Study notes:** Intentionally “semi-helpful”; relies on caller using decompression mode.

## FILE: `sources/base-system/file/magic/Magdir/gpt`
- **Purpose:** Detect GPT partition tables while avoiding duplicate/plain MBR reporting.
- **Important symbols/config:** Deep MBR gate checks, protective partition `0xEE` slot logic, sector-size probing (512..8192), named subrules `gpt-mbr-type` and `gpt-table`, plus nonstandard LBA0 GPT detection.
- **Dependencies:** Relies heavily on MBR structure offsets and `use` subrules.
- **Integration role:** Storage forensic/system image classification with GPT metadata output.
- **Risks:** Extremely complex branching; acknowledged ambiguity when probing larger assumed sector sizes; maintenance difficulty high.
- **Study notes:** Read top comments and named subrules first; they explain why logic is duplicated and how false positives are constrained.

## FILE: `sources/base-system/file/magic/Magdir/gpu`
- **Purpose:** Detect GPU-related binary artifacts (SPIR-V and Vulkan traces).
- **Important symbols/config:** SPIR-V magic `0x07230203` in both endiannesses with version/generator; Vulkan trace marker at offset 8 (`0xABADD068ADEAFD0C`) both endians.
- **Dependencies:** Straight endian branches.
- **Integration role:** Developer tooling support for shader/trace files.
- **Risks:** Minimal; short fixed signatures should be reliable.
- **Study notes:** Clean example of endian-parallel definitions.

## FILE: `sources/base-system/file/magic/Magdir/grace`
- **Purpose:** Detect ACE/gr and Grace plot/project related files.
- **Important symbols/config:** Distinct ASCII headers for parameter/project/fit files; legacy binary signature for old ACE/gr binary with version char extraction.
- **Dependencies:** Standalone text/binary checks.
- **Integration role:** Scientific plotting workflow artifact identification.
- **Risks:** Legacy signatures; potential overlap with arbitrary text headers is low but possible.
- **Study notes:** Comment guards (“PLEASE DO NOT REMOVE THIS LINE”) indicate historical maintenance conventions.

## FILE: `sources/base-system/file/magic/Magdir/graphviz`
- **Purpose:** Placeholder/commented-out Graphviz text detection.
- **Important symbols/config:** Regex rules for `graph`/`digraph` are disabled due to overmatching.
- **Dependencies:** None active.
- **Integration role:** Currently no effective detection contribution.
- **Risks:** If re-enabled as-is, high false-positive rate (explicitly documented).
- **Study notes:** This file is a policy signal: accuracy favored over broad heuristic matching.

## FILE: `sources/base-system/file/magic/Magdir/gringotts`
- **Purpose:** Detect Gringotts encrypted data files and decode algorithm flags.
- **Important symbols/config:** `GRG` root magic; version branch (`1`, `2`, `3`, `>3`); bitmask decoding at offset 8 for cipher/hash/compression/level.
- **Dependencies:** Uses bitmask comparisons extensively.
- **Integration role:** Security-tool specific recognition with parameter hints.
- **Risks:** Legacy crypto nomenclature; version >3 only generic text (unknown details).
- **Study notes:** Useful compact example of feature bitfield decoding in magic syntax.

## FILE: `sources/base-system/file/magic/Magdir/hardware`
- **Purpose:** Detect EDID monitor descriptor blobs.
- **Important symbols/config:** Standard EDID 8-byte header; reports version from bytes 18/19.
- **Dependencies:** Standalone.
- **Integration role:** Hardware metadata identification (display descriptors).
- **Risks:** Minimal; classic fixed header.
- **Study notes:** Simple and robust detector.

## FILE: `sources/base-system/file/magic/Magdir/hitachi-sh`
- **Purpose:** Detect Hitachi Super-H COFF-related object/executable variants.
- **Important symbols/config:** Endian variants and explicit machine IDs (`0x01a2`...`0x01a8`), with shared `display-coff` subrule usage; strength reduced for generic COFF-like probes.
- **Dependencies:** Depends on `display-coff` named rule from COFF magdir.
- **Integration role:** Architecture-specific specialization layered on common COFF parsing.
- **Risks:** Collision concerns are documented (e.g., NTFS sector, PGN compressed); generic COFF tests are intentionally weakened.
- **Study notes:** Good example of combining generic COFF renderer with architecture filters.

## FILE: `sources/base-system/file/magic/Magdir/hp`
- **Purpose:** Large legacy HP/Apollo/PA-RISC/Human calculator/core-dump format detection set.
- **Important symbols/config:** Extensive magic tables for PA-RISC generations, old archives, calculator binaries/text, HP-UX core-file multi-order parsing, plus reuse of `display-coff`.
- **Dependencies:** COFF subrule dependency; many architecture-specific constants and layout assumptions.
- **Integration role:** Historical UNIX/platform coverage and forensic identification depth.
- **Risks:** Very high complexity and age; broad numeric signatures can collide; core-dump permutations are verbose and fragile.
- **Study notes:** Segment mentally by domain (PA-RISC execs, calculators, core dumps) before modifying; comments contain critical provenance/context.

## FILE: `sources/base-system/file/magic/Magdir/human68k`
- **Purpose:** Placeholder for Human68k format rules.
- **Important symbols/config:** All candidate rules are commented out; notes indicate signatures were too short/unsafe.
- **Dependencies:** None active.
- **Integration role:** Currently inactive; documents prior attempts.
- **Risks:** No detection coverage for Human68k at present.
- **Study notes:** Any reintroduction needs stronger discriminators to avoid collisions.

## FILE: `sources/base-system/file/magic/Magdir/ibm370`
- **Purpose:** Detect IBM 370/z-family executable and data formats (SysV variants, NETDATA, z/OS program objects, AWS tape files).
- **Important symbols/config:** Multiple octal magic values for executable flavors; EBCDIC signatures for NETDATA and `IEWPLMH`; simple AWS structural check.
- **Dependencies:** Big-endian numeric parsing and EBCDIC byte-string matches.
- **Integration role:** Mainframe artifact recognition support.
- **Risks:** Legacy format overlap possible; sparse deep validation in some branches.
- **Study notes:** Comments capture naming/history ambiguity (USS/370 vs AIX labels), useful when reconciling output expectations.

## FILE: `sources/base-system/file/magic/Magdir/ibm6000`
- **Purpose:** Detect AIX/RS6000/XCOFF-related binaries, archives, catalogs, backup formats, and core files.
- **Important symbols/config:** Core magic `0x01df` with `display-coff`; additional IDs for 64-bit XCOFF, AIX catalogs, `<aiaff>/<bigaf>` archives, backup formats, and heuristic core detection.
- **Dependencies:** `display-coff` subrule, plus heuristic bitmask checks.
- **Integration role:** AIX platform-specific typing.
- **Risks:** Several rules marked “too general” in comments; potential false positives (including FAT/core overlaps).
- **Study notes:** Pay attention to negative comments (`GRR`) when evaluating confidence of each branch.

## FILE: `sources/base-system/file/magic/Magdir/icc`
- **Purpose:** Deep ICC/ICM color profile identification and metadata extraction.
- **Important symbols/config:** Named rule `color-profile`; anchor `acsp` at offset 36; platform tags (`APPL/MSFT/...`), version parsing, color space/PCS/device class, flags, attributes, rendering intent, tag-table probes (`desc`, `cprt`), extension/mime logic.
- **Dependencies:** Heavy structured parsing with many guards and exceptions; fallthrough generic `acsp` handler.
- **Integration role:** High-value media workflow metadata introspection from profile binaries.
- **Risks:** Very complex and exception-heavy; prone to edge-case misreporting on nonconformant profiles.
- **Study notes:** Treat this as parser-like logic; understanding guard conditions is essential before edits.

## FILE: `sources/base-system/file/magic/Magdir/iff`
- **Purpose:** Detect IFF `FORM` container and many subtype families (audio/image/3D/docs/interactive fiction).
- **Important symbols/config:** Root `FORM`, subtype at offset 8 (`AIFF`, `AIFC`, `ILBM...`, `LWO2`, `IFRS`, etc.), some subtype-specific fields (dimensions/frame counts).
- **Dependencies:** Container-style branching with subtype strings; mime/ext for select families.
- **Integration role:** Broad legacy multimedia/container identification.
- **Risks:** Subtype list is long; missing/unknown FORM types fall back to generic “IFF data.”
- **Study notes:** Good reference for container + subtype discrimination pattern in Magdir.

