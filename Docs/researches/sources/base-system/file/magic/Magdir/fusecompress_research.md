# Research: sources/base-system/file/magic/Magdir/fusecompress

Source group: `group-002057-0227a54c36f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Magdir/database`
- **Purpose:** Comprehensive `file(1)` signatures for many database/container formats (GDBM, Berkeley DB, xBase family, Access/ESE, PostgreSQL dump/WAL, Tokyo Cabinet, Redis RDB, etc.).
- **Important symbols/config:** Heavy use of nested tests and reusable `name` blocks (`xbase-type`, `xbase-date`, `dbase3-memo-print`, `xbase-index`, `pgwal`); lots of endian-specific variants and version decoding.
- **Dependencies/integration:** Integrates with other Magdir entries via `use` indirection and `indirect` checks; sets MIME/extension metadata used by higher-level identification output.
- **Risks:** Very high false-positive surface due to many weak/legacy formats, mitigated with layered guards; xBase/DBT logic is complex and fragile to offset mistakes.
- **Study notes:** Treat this file as a mini-rule-engine; start with xBase blocks and PostgreSQL WAL block to understand style (guard → classify → enrich output).

## `Magdir/dataone`
- **Purpose:** Detect DataONE-related XML metadata schemas (EML, ORE/RDF, onedcx, FGDC, Mercury, ISO TC211 variants, Dryad profile).
- **Important symbols/config:** Uses XML prolog anchor plus `search`/`regex` over first 1KB; emits schema URI-like identifications and XML MIME.
- **Dependencies/integration:** Relies on textual XML tokens only; no cross-file macro dependencies.
- **Risks:** Namespace/token-based matching can misclassify unrelated XML containing similar identifiers.
- **Study notes:** Good example of lightweight semantic XML detection instead of strict structural parsing.

## `Magdir/dbpf`
- **Purpose:** Detect Maxis DBPF package archives used by Sims/SimCity ecosystem.
- **Important symbols/config:** `DBPF` magic at offset 0; decodes major/minor version, file count, creation/modification timestamps.
- **Dependencies/integration:** Self-contained; exports MIME and multiple game-related extensions.
- **Risks:** Low complexity; main risk is timestamp interpretation portability.
- **Study notes:** Clean canonical binary signature block with useful metadata extraction.

## `Magdir/der`
- **Purpose:** Detect DER-encoded cryptographic artifacts (certificate requests, key pairs, certificates, PKCS#7 signed data).
- **Important symbols/config:** Uses DER-specific operators (`der seq`, `obj_id*`, `int*`, string types) and `certinfo` macro for X.509 name fields.
- **Dependencies/integration:** Depends on `file` DER parser capabilities; reusable `name certinfo` block is central.
- **Risks:** Legacy assumptions (e.g., RSA exponent `010001`, bit-size heuristics) may miss modern/non-RSA structures or mislabel edge cases.
- **Study notes:** Focus on OID checks and nested sequence traversal to understand detection confidence.

## `Magdir/diamond`
- **Purpose:** Detect old Diamond multimedia document format.
- **Important symbols/config:** Single textual prefix match with truncated protocol marker.
- **Dependencies/integration:** Self-contained.
- **Risks:** Very weak/legacy signature; likely collision-prone.
- **Study notes:** Minimal historical rule retained for backward compatibility.

## `Magdir/dif`
- **Purpose:** Detect Data Interchange Format (DIF) spreadsheet text.
- **Important symbols/config:** Multi-step text guards (`TABLE`, `0,`, `TUPLES`) and optional generator/comment extraction.
- **Dependencies/integration:** Pure text parsing; sets `application/x-dif` + `.dif`.
- **Risks:** Text-based detection can clash with arbitrary plain text starting with DIF-like tokens.
- **Study notes:** Good pattern for reducing false positives with staged textual anchors.

## `Magdir/diff`
- **Purpose:** Detect patch/diff outputs (plain, context, unified, RCS/CVS), plus binary diff formats (BSDIFF, Courgette, rdiff).
- **Important symbols/config:** `diff-unified` named block, strong strength boost for unified diff, multiple entry strings (`---`, `***`, `Index:`), and binary magics (`BSDIFF40`, `GBSDIF42`).
- **Dependencies/integration:** Uses `indirect` to parse embedded compression data in BSDIFF.
- **Risks:** Text overlaps with source files are managed by strength tuning; still possible edge ambiguity.
- **Study notes:** This file demonstrates deliberate precedence engineering via `!:strength`.

## `Magdir/digital`
- **Purpose:** Detect Digital/DEC formats (Alpha COFF variants, core dumps, ddis/ddif, locale tables, profiling).
- **Important symbols/config:** COFF machine/magic checks, legacy DEC-specific string/short constants.
- **Dependencies/integration:** Reuses `display-coff` helper from broader magic set.
- **Risks:** Includes known “too general” patterns (explicitly commented), so collision risk exists.
- **Study notes:** Historical compatibility-heavy; several signatures are intentionally broad.

## `Magdir/dolby`
- **Purpose:** Decode AC-3 (ATSC A/52 / Dolby Digital) stream parameters.
- **Important symbols/config:** Syncword `0x0b77`, then bitfield decoding for sample rate, channel mode, LFE, service type, bitrate.
- **Dependencies/integration:** Pure binary bitmask logic; outputs Dolby MIME.
- **Risks:** Reserved/undefined bit patterns may still be labeled; stream truncation could confuse detail output.
- **Study notes:** Strong example of compact bitfield interpretation rules.

## `Magdir/dump`
- **Purpose:** Detect UNIX dump backup formats (old/new/UFS2, endian variants, PDP-11 variant).
- **Important symbols/config:** Named blocks (`new-dump-be`, `old-dump-be`, `ufs2-dump-be`) with shared metadata extraction (dates, volume, level, labels, fs/device/host).
- **Dependencies/integration:** Uses `use` and byte-order inversion (`\^`).
- **Risks:** Cross-format confusion with other binary blobs at overlapping offsets is possible; one rule lowers strength explicitly.
- **Study notes:** Good template for one logical format with many endian/layout variants.

## `Magdir/dwarfs`
- **Purpose:** Detect DwarFS filesystem images with/without prepended headers.
- **Important symbols/config:** `dwarfsversion` and `dwarfscompression` named macros; validates current and next `DWARFS` block markers.
- **Dependencies/integration:** Uses `search` + recursive `indirect` for header-scanning mode.
- **Risks:** Header search capped at 64KiB; images with longer headers may be missed.
- **Study notes:** Robustness comes from multi-block validation, not magic string alone.

## `Magdir/dyadic`
- **Purpose:** Detect Dyalog APL file types (workspace, component files, session, mapped files, transfer file).
- **Important symbols/config:** Primary masked magic `0xaa00` pattern + subtype byte mapping (`0x01..0x1a`, `0x80`) and version bytes.
- **Dependencies/integration:** Self-contained.
- **Risks:** Dense subtype taxonomy; partial/unknown subtype handling may age as format evolves.
- **Study notes:** Useful for understanding bitmask-gated family detection then subtype expansion.

## `Magdir/ebml`
- **Purpose:** Detect generic EBML container and emit creator snippet.
- **Important symbols/config:** EBML header ID `0x1a45dfa3` + nearby creator token search.
- **Dependencies/integration:** Self-contained, generic (not Matroska-specific deep parsing).
- **Risks:** Very broad by design; only shallow metadata extraction.
- **Study notes:** Minimal EBML probe rule.

## `Magdir/edid`
- **Purpose:** Detect EDID dump blobs and version.
- **Important symbols/config:** Standard EDID header `00 ff ff ff ff ff ff 00`; version from bytes 18/19.
- **Dependencies/integration:** Self-contained.
- **Risks:** None notable; highly specific header.
- **Study notes:** Straightforward fixed-structure signature.

## `Magdir/editors`
- **Purpose:** Detect editor-related artifacts (T602 docs, Vim encrypted/swap, nano swap, Kate swap).
- **Important symbols/config:** `vimnanoswap` named block reused by Vim and nano; VimCrypt method tags `01!/02!/03!`.
- **Dependencies/integration:** Shared swap parsing macro across editors.
- **Risks:** Swap-file metadata parsing assumes stable offsets; version drift could affect details.
- **Study notes:** Good reuse pattern for structurally similar formats.

## `Magdir/efi`
- **Purpose:** Detect Universal EFI binaries, EFI Signature Lists, and EFI bytecode COFF objects.
- **Important symbols/config:** Universal magic `0x0ef1fab9`; many GUID mappings in `efi_sig_list`; variant handling for raw ESL vs efivarfs representation.
- **Dependencies/integration:** Uses global `display-coff`.
- **Risks:** ESL size heuristics (“smaller than 16MiB”) are assumptions, though guarded.
- **Study notes:** Strong example of GUID-based semantic classification.

## `Magdir/elf`
- **Purpose:** Core ELF detector with rich decoding: class, endianness, file type, machine architecture, ABI/OS, plus PS4 SELF.
- **Important symbols/config:** Large named helper blocks (`elf-le`, `elf-mips`, `elf-sparc`, `elf-pa-risc`, `elf-riscv`), extensive `e_machine` mapping, MIME branching for executable/shared/core/object.
- **Dependencies/integration:** Central to many workflows; relies on byte-order inversion and helper blocks.
- **Risks:** Massive enumeration can drift vs evolving registries; some unofficial/obsolete IDs included intentionally.
- **Study notes:** Treat as reference map of ELF metadata decoding strategy, including strength boost on `\x7fELF`.

## `Magdir/encore`
- **Purpose:** Detect Encore executable/object variants.
- **Important symbols/config:** Two primary short magics (`0x154`, `0x155`) and subtype flags/version output.
- **Dependencies/integration:** Self-contained.
- **Risks:** Comments note uncertain byte-order assumptions.
- **Study notes:** Legacy rule with minimal modern relevance.

## `Magdir/epoc`
- **Purpose:** Detect Psion/EPOC Series 5 files by UID chains (documents, binaries, installers, drivers, data files).
- **Important symbols/config:** Primary UID words at offsets 0/4/8; maps many application/file-type UIDs to labels and MIME.
- **Dependencies/integration:** Self-contained.
- **Risks:** UID-only detection may overmatch if random data aligns, though probability is low.
- **Study notes:** Good catalog-style signature table for platform-specific file ecology.

## `Magdir/erlang`
- **Purpose:** Detect Erlang BEAM/JAM/DETS artifacts.
- **Important symbols/config:** Old BEAM magic `\0177BEAM!`, modern `FOR1` + `BEAM`, JAM timestamp/version literals, DETS magic quad.
- **Dependencies/integration:** Self-contained.
- **Risks:** JAM detection uses fixed historical strings; narrow but brittle.
- **Study notes:** Covers both VM bytecode and database artifact types.

## `Magdir/espressif`
- **Purpose:** Detect Tasmota ESP8266 configuration dump files.
- **Important symbols/config:** `cfg_holder` value + XOR-obfuscated fields for version and hostname extraction.
- **Dependencies/integration:** Self-contained.
- **Risks:** Highly firmware-version-specific offsets/obfuscation constants; prone to break with upstream format changes.
- **Study notes:** Good example of decoding obfuscated but fixed-layout config blobs.

## `Magdir/esri`
- **Purpose:** Detect ESRI Shapefile headers and shape subtype.
- **Important symbols/config:** Big-endian file code `9994`, zeroed reserved words, little-endian version/type fields.
- **Dependencies/integration:** Self-contained; `.dbf` sidecars are handled elsewhere.
- **Risks:** Header-only detection doesn’t validate full geometry consistency.
- **Study notes:** Clean dual-endian-in-one-structure parsing case.

## `Magdir/etf`
- **Purpose:** Detect Erlang External Term Format (ETF) payloads.
- **Important symbols/config:** Starts at byte `131`, then tag-based subtype reporting (`NEW_FLOAT_EXT`, `MAP_EXT`, etc.).
- **Dependencies/integration:** Self-contained; explicitly noted as weak.
- **Risks:** Signature is too weak and may produce false positives; comment states not enabled by default in practice.
- **Study notes:** Useful tag dictionary for ETF introspection, but confidence is limited.

## `Magdir/fcs`
- **Purpose:** Detect Flow Cytometry Standard files.
- **Important symbols/config:** Simple magic strings `FCS1.0`, `FCS2.0`, `FCS3.0`.
- **Dependencies/integration:** Self-contained.
- **Risks:** Minimal validation beyond header.
- **Study notes:** Very small, clear versioned signature set.

## `Magdir/filesystems`
- **Purpose:** Extremely broad filesystem/boot/disk-image identification hub (MBR, FAT/NTFS/exFAT, ISO/UDF, ext*, btrfs, xfs, squashfs, firmware images, bootloaders, many niche formats).
- **Important symbols/config:** Many named helper blocks (`partid`, `partition-table`, `partition-entry`, `DOS-filename`, `ffsv1/ffsv2`, `extendedarea/NSR0`, etc.), heavy `!:strength` tuning, deep nested bootloader fingerprint logic.
- **Dependencies/integration:** Major integration node across Magdir; uses `indirect`, helper `use`, cross-format disambiguation, and extensive extension/MIME tagging.
- **Risks:** Highest maintenance/false-positive complexity in this batch; many historical heuristics and language-specific string checks can be brittle.
- **Study notes:** Study in layers: (1) partition primitives, (2) DOS/MBR boot sectors, (3) filesystem superblocks, (4) optical media formats. Avoid editing without regression samples.

## `Magdir/finger`
- **Purpose:** Detect fingerprint-data files from libfprint and audfprint.
- **Important symbols/config:** `FP1`/`FP2` with driver/devtype fields; `audfprinthash` / `audfprintpeak` signatures and extensions.
- **Dependencies/integration:** Self-contained.
- **Risks:** Low; signatures are specific.
- **Study notes:** Small modern addition; practical for biometric/audio tooling artifacts.

## `Magdir/firmware`
- **Purpose:** Detect many firmware/package formats (Frontier Silicon, HPE iLO, POWER containers, Cortex-M images, ESP-IDF images/partitions, AVR, Intel HEX, RP2040, Silicon Labs, Allwinner, DJI, NXP i.MX RT, etc.).
- **Important symbols/config:** Multiple named helpers (`egon-details`, `toc0-item`, `toc1-item`, `flexspi-fw`, `intel-hex`), architecture-aware vector-table heuristics, explicit SoC IDs and metadata extraction.
- **Dependencies/integration:** Integrates with generic binary parsers via bitmasks, `indirect`, and nested layout checks.
- **Risks:** Firmware ecosystems evolve quickly; fixed offsets and magic constants may lag vendor changes.
- **Study notes:** Prefer segment-by-segment reading; ESP and Cortex-M blocks are especially useful for practical reverse triage.

## `Magdir/flash`
- **Purpose:** Detect Flash ecosystem formats (SWF variants, FLV, Freehand docs).
- **Important symbols/config:** `swf-details` named block handles uncompressed (`FWS`-style), zlib (`CWS`), and LZMA (`ZWS`) with version extraction.
- **Dependencies/integration:** Shared SWF detail macro reused after prechecks.
- **Risks:** Some SWF header variants rely on bit-pattern heuristics that can be edge-sensitive.
- **Study notes:** Clear compressed/uncompressed branching pattern.

## `Magdir/flif`
- **Purpose:** Detect FLIF image/animation files and basic attributes.
- **Important symbols/config:** `FLIF` magic, mode flags for colorspace/interlace/animation, dimensions, bit depth, frame count.
- **Dependencies/integration:** Self-contained.
- **Risks:** Legacy format; parser support relevance may be limited.
- **Study notes:** Compact encoding of many presentation properties from early header bytes.

## `Magdir/fonts`
- **Purpose:** Broad font-format detector (Type1/PFB/PFM, X11 SNF/BDF/PCF, TrueType/OpenType/TTC, WOFF/WOFF2, FIGlet, DOS CPI, GDOS, FontForge SFD, EOT, fontconfig cache, etc.).
- **Important symbols/config:** Named helpers (`sfnt-font`, `sfnt-names`, `woff`, `fc-cache-*`, `gdos-font`); strong MIME/extension coverage and many anti-false-positive guards.
- **Dependencies/integration:** Integrates with many adjacent domains (PostScript, text, binary containers); relies on regex/search and endian-aware table parsing.
- **Risks:** Huge heterogeneity plus historical quirks; high chance of regressions if offsets/guards change.
- **Study notes:** For maintenance, isolate by family: PostScript, SFNT/OTF/TTC, web fonts, bitmap/X11, platform caches.

## `Magdir/forth`
- **Purpose:** Detect FORTH source and OpenFirmware/cForth dictionary images across architectures.
- **Important symbols/config:** Regex-based source recognition (stack diagrams, `:` ... `;` words) plus binary dictionary signatures for ARM/x86/PPC/MIPS/cForth.
- **Dependencies/integration:** Self-contained.
- **Risks:** Source regexes may hit false positives in unusual text; binary dictionaries rely on fixed header structure.
- **Study notes:** Nice dual-mode (text + binary runtime image) detection example.

## `Magdir/fortran`
- **Purpose:** Detect FORTRAN source text.
- **Important symbols/config:** First 100-line regex heuristics favoring classic `C`/whitespace-leading style; reduced strength.
- **Dependencies/integration:** Self-contained text heuristic.
- **Risks:** Old-style FORTRAN heuristic; modern free-form Fortran may be missed.
- **Study notes:** Conservative, legacy-oriented detector.

## `Magdir/frame`
- **Purpose:** Detect FrameMaker ecosystem formats (Maker documents, MIF, dictionaries, screen fonts, MML, book files, IPL).
- **Important symbols/config:** Multiple XML-like textual anchors (`<MakerFile`, `<MIFFile`, `<Bookfile`, etc.), version extraction, help-file subdetection.
- **Dependencies/integration:** Primarily text-based; extensive MIME/extension mapping.
- **Risks:** Text-token overlap with generic text can happen, mitigated with added guards/searches.
- **Study notes:** Strong historical format family mapping with practical subtype discrimination.

## `Magdir/freebsd`
- **Purpose:** Detect legacy FreeBSD-specific binaries/core/hints/minidumps/scrshots.
- **Important symbols/config:** a.out-like magics with flag/entrypoint interpretation, core-file structural hack, `ld.so` hints signatures, minidump architecture branch logic.
- **Dependencies/integration:** Self-contained; complements generic ELF handling for older artifacts.
- **Risks:** Heuristics for old formats are architecture/era-specific and may be noisy on random binaries.
- **Study notes:** Valuable as archival OS-format knowledge; less relevant for modern ELF-only systems.

## `Magdir/fsav`
- **Purpose:** Detect antivirus-related data files (F-Prot/fsav signatures, ClamAV DB, AVG vault, EICAR test string, Avira quarantine).
- **Important symbols/config:** `ClamAV-VDB:` header parsing with metadata fields and optional tar/gzip follow-up; multiple AV-vendor-specific fixed signatures.
- **Dependencies/integration:** Uses `indirect`/`tar-file` integration for embedded database payload forms.
- **Risks:** Vendor format changes can invalidate field offsets; some older fsav signatures are commented out due weakness.
- **Study notes:** Good example of operational/security artifact detection beyond “document/media” formats.

## `Magdir/fusecompress`
- **Purpose:** Detect FuseCompress-wrapped data and codec type.
- **Important symbols/config:** Fixed 3-byte magic, one-byte format selector (`none/bz2/gz/lzo/xor`), uncompressed size field.
- **Dependencies/integration:** Self-contained.
- **Risks:** Small signature footprint; possible accidental matches in arbitrary binary data.
- **Study notes:** Minimal wrapper-format detector with useful inline metadata.

