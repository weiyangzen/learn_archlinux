# Research: sources/base-system/file/magic/Magdir/ole2compounddocs

Source group: `group-002061-4143223a7495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/file/magic/Magdir/msdos`
- **Purpose:** Primary DOS/Windows-family detector: batch scripts, MZ/NE/LE/LX/PE executables, DOS extenders, drivers, installers/SFX stubs, legacy Office/graphics/help/data formats.
- **Important symbols/config:** Heavy use of `MZ` root branch, `e_lfanew` (`0x3c`), `e_lfarlc` (`0x18`), PE subsystem switch (`0x3c+92`), and named subroutines (`mz-unrecognized`, `mz-next-overlay`, `lx-executable`, `msdos-driver`, `msdos-com`, etc.).
- **Dependencies:** Internal `use` graph is large; also relies on ordering with other Magdir files (comments explicitly mention avoiding conflicts with `filesystems`, `linux`, `gnu`, `pgp`, `windows`, `ole2compounddocs`, etc.).
- **Integration role:** One of the highest-impact classifier files; provides MIME/extension normalization for many Windows-era binary families and catches deeply nested/stubbed containers.
- **Risks/study notes:** Very high false-positive risk due to heuristic string scans and legacy overlap; rule order is critical. Preserve precedence and regression-test against broad corpora before edits.

### `sources/base-system/file/magic/Magdir/msooxml`
- **Purpose:** Detect OOXML ZIP containers (`docx/pptx/xlsx`) and related ZIP-based ecosystems (Visio XML, Silverlight app, NuGet).
- **Important symbols/config:** Named rule `msooxml`; scans ZIP local headers (`PK\003\004`) and repeated fallback hops to 2nd–6th entries, not just first member.
- **Dependencies:** Depends on generic ZIP parsing behavior from `file` magic engine; complements OLE2/legacy Office rules.
- **Integration role:** Distinguishes modern Office XML formats from generic ZIP and misordered LibreOffice-generated archives.
- **Risks/study notes:** Entry-order heuristics can miss unusual packagers or collide with non-OOXML ZIPs that share folder names.

### `sources/base-system/file/magic/Magdir/msvc`
- **Purpose:** Detect Microsoft Visual C ecosystem artifacts (`.aps`, `.ide`, `.res`, OMF `.lib`, `.pch`, `.pdb`, etc.).
- **Important symbols/config:** Strong OMF library parser (`omf-lib`) with dictionary/page-size checks and optional record introspection (`THEADR/LNAMES/COMMENT`).
- **Dependencies:** Uses OMF conventions and Microsoft PDB signatures; mostly self-contained.
- **Integration role:** Provides build-toolchain artifact recognition beyond executable formats.
- **Risks/study notes:** Some signatures are old/ambiguous; maintain checksum/record-length sanity checks to reduce collisions.

### `sources/base-system/file/magic/Magdir/msx`
- **Purpose:** Identify MSX music/image/ROM/cassette and related retro-computing formats.
- **Important symbols/config:** Multiple fixed signatures (`MGS`, `KSSX`, `AB`, cassette magic), bitfield decoding for soundchips/video modes/ROM metadata.
- **Dependencies:** Mostly standalone; relies on endianness-aware numeric tests.
- **Integration role:** Niche but broad coverage for emulator/archival workflows.
- **Risks/study notes:** Many format variants are community-documented; unknown/clone formats can evade strict signature checks.

### `sources/base-system/file/magic/Magdir/mup`
- **Purpose:** Detect Mup music publisher source files via optional header conventions.
- **Important symbols/config:** `search/1 //!Mup` plus version/vendor parsing (`-Arkkra`, dotted version handling).
- **Dependencies:** Text-pattern only.
- **Integration role:** Lightweight source-text classifier.
- **Risks/study notes:** Header is optional in ecosystem, so recall is intentionally limited.

### `sources/base-system/file/magic/Magdir/music`
- **Purpose:** Detect selected music notation/project formats (Bagpipe, Bars & Pipes, Sibelius).
- **Important symbols/config:** Strong `SIBELIUS` signature with many version byte patterns and MIME assignment.
- **Dependencies:** Standalone binary signatures.
- **Integration role:** Adds high-value desktop music-app format detection.
- **Risks/study notes:** Version mapping is enumerated; future Sibelius versions need explicit extension.

### `sources/base-system/file/magic/Magdir/nasa`
- **Purpose:** Detect NASA SPICE binary and transfer formats.
- **Important symbols/config:** `DAF/SPK` and `DAFETF NAIF DAF ENCODED`.
- **Dependencies:** None.
- **Integration role:** Small, precise scientific-format detector.
- **Risks/study notes:** Narrow scope (SPICE families beyond listed magic not covered here).

### `sources/base-system/file/magic/Magdir/natinst`
- **Purpose:** Detect National Instruments resource/code file families (LabVIEW/VXI/etc.).
- **Important symbols/config:** `RSRC`, `VMAP`, plus subtype fields at offsets 8/10 (`LV`, `SB`, `IN`, `AR`, etc.).
- **Dependencies:** None.
- **Integration role:** Toolchain/vendor-specific classifier.
- **Risks/study notes:** Comments note incomplete NI ecosystem coverage.

### `sources/base-system/file/magic/Magdir/ncr`
- **Purpose:** Detect NCR Tower/Tower32 object/executable variants.
- **Important symbols/config:** Multiple machine magics with flags for stripped/executable/version.
- **Dependencies:** None.
- **Integration role:** Legacy UNIX object-format support.
- **Risks/study notes:** Old platform rules; low modern test coverage likely.

### `sources/base-system/file/magic/Magdir/netbsd`
- **Purpose:** Identify NetBSD a.out/ECOFF/core/kernel-core/ktrace formats across architectures.
- **Important symbols/config:** Shared named handlers (`netbsd-*`, `netbsd-core`, `ktrace`) and many architecture-specific magic constants.
- **Dependencies:** Interacts conceptually with generic `aout`/`elf` handling.
- **Integration role:** Core BSD binary forensics coverage.
- **Risks/study notes:** Large legacy matrix; easy to regress architecture-specific branches.

### `sources/base-system/file/magic/Magdir/netscape`
- **Purpose:** Detect old Netscape/AOL/Net2Phone-era data files.
- **Important symbols/config:** Fixed binary/text headers for `.nab`, `.snm`, `.art`, etc.
- **Dependencies:** None.
- **Integration role:** Historical desktop/internet artifact recognition.
- **Risks/study notes:** Very legacy; weak practical relevance but low maintenance cost.

### `sources/base-system/file/magic/Magdir/netware`
- **Purpose:** Detect NetWare Loadable Modules.
- **Important symbols/config:** Single strong string and `.nlm` extension.
- **Dependencies:** None.
- **Integration role:** Small legacy enterprise rule.
- **Risks/study notes:** Minimal heuristic complexity.

### `sources/base-system/file/magic/Magdir/news`
- **Purpose:** Detect Sun NeWS/OpenFont/X11-NeWS font artifacts.
- **Important symbols/config:** ASCII starts (`StartFontMetrics`) plus several fixed big-endian tags.
- **Dependencies:** None.
- **Integration role:** Legacy font ecosystem support.
- **Risks/study notes:** Short rule set; collisions unlikely.

### `sources/base-system/file/magic/Magdir/nifty`
- **Purpose:** Detect NIfTI-1/2 neuroimaging files with detailed metadata extraction.
- **Important symbols/config:** NIfTI magic at offset 344/4, endianness bifurcation, subroutines for datatype/dim/xform/units.
- **Dependencies:** Internal named-rule graph (`nifti1`, `nifti2`, `nifti*-dim-le`, etc.).
- **Integration role:** High-value scientific format classifier with semantic output.
- **Risks/study notes:** Endianness and offset correctness are critical; verify against both `.nii` and paired header/data variants.

### `sources/base-system/file/magic/Magdir/nim-lang`
- **Purpose:** Heuristic identification of Nim source code.
- **Important symbols/config:** Multi-stage text searches (`import` + common stdlib module + `proc/template/let` + `when`).
- **Dependencies:** Text heuristics only.
- **Integration role:** Language-source detection where no shebang/signature exists.
- **Risks/study notes:** Heuristic by design; false positives/negatives depend on coding style.

### `sources/base-system/file/magic/Magdir/nitpicker`
- **Purpose:** Detect Nitpicker flow files and print telemetry fields.
- **Important symbols/config:** `NPFF` header, version/date/byte/flow counters.
- **Dependencies:** None.
- **Integration role:** Niche network-flow tooling support.
- **Risks/study notes:** Straightforward fixed-layout parser.

### `sources/base-system/file/magic/Magdir/numpy`
- **Purpose:** Detect NumPy `.npy` serialized arrays.
- **Important symbols/config:** `\x93NUMPY`, version bytes, header length.
- **Dependencies:** None.
- **Integration role:** Common scientific Python artifact detection.
- **Risks/study notes:** Does not parse dtype/shape text here; only container header.

### `sources/base-system/file/magic/Magdir/oasis`
- **Purpose:** Detect OASIS semiconductor layout stream files.
- **Important symbols/config:** Exact `%SEMI-OASIS\r\n` signature.
- **Dependencies:** None.
- **Integration role:** EDA format recognition.
- **Risks/study notes:** Strong signature; very low ambiguity.

### `sources/base-system/file/magic/Magdir/ocaml`
- **Purpose:** Detect OCaml compiled artifact classes.
- **Important symbols/config:** `Caml1999` plus type byte (`X/I/O/A/Y/Z/M/N`) and version text.
- **Dependencies:** None.
- **Integration role:** OCaml build artifact introspection.
- **Risks/study notes:** Targets classic OCaml magic layout.

### `sources/base-system/file/magic/Magdir/octave`
- **Purpose:** Detect Octave binary data files.
- **Important symbols/config:** `Octave-1-L` / `Octave-1-B`.
- **Dependencies:** None.
- **Integration role:** Numeric/scientific data identification.
- **Risks/study notes:** Limited to these header generations.

### `sources/base-system/file/magic/Magdir/ole2compounddocs`
- **Purpose:** Master classifier for OLE2/CFBF containers and many embedded app-specific types (Office, Visio, MSI, Works, Corel, StarOffice, etc.).
- **Important symbols/config:** Base CFBF magic; deep directory/CLSID logic via `ole2-directory` and `ole2-unknown`; extensive MIME/ext mapping by stream names and GUIDs.
- **Dependencies:** Strong integration with other Magdir rules (Office legacy/OOXML split, windows artifacts, thumbnails, installers).
- **Integration role:** Central detection hub for pre-OOXML Microsoft and many third-party structured-storage formats.
- **Risks/study notes:** Very high complexity and maintenance burden; precedence and offset assumptions (sector size/version) must be regression-tested heavily.

### `sources/base-system/file/magic/Magdir/olf`
- **Purpose:** Detect OLF executables/objects/core-like files (ELF-like legacy format).
- **Important symbols/config:** `\177OLF`, class/endianness/os/machine/type decoding with separate LSB/MSB branches.
- **Dependencies:** Standalone.
- **Integration role:** Historical executable-format support.
- **Risks/study notes:** Many “invalid byte order” annotations indicate subtle compatibility traps.

### `sources/base-system/file/magic/Magdir/openfst`
- **Purpose:** Detect OpenFst binary FST and FAR archives.
- **Important symbols/config:** Magic integers (`0x7eb2fdd6`, `0x56515c`, `0x7eb2f35c`) plus pstring metadata fields.
- **Dependencies:** None.
- **Integration role:** ML/NLP finite-state artifacts.
- **Risks/study notes:** Version/type fields are parsed but not deeply validated.

### `sources/base-system/file/magic/Magdir/opentimestamps`
- **Purpose:** Detect OpenTimestamps proof files.
- **Important symbols/config:** Full `OpenTimestamps` + `Proof` byte-sequence check.
- **Dependencies:** None.
- **Integration role:** Cryptographic timestamp proof identification.
- **Risks/study notes:** Strong binary signature; low false-positive chance.

### `sources/base-system/file/magic/Magdir/oric`
- **Purpose:** Detect Oric tape/disk image formats.
- **Important symbols/config:** Tape leader bytes with subtype flags; `ORICDISK` / `MFM_DISK` image tags.
- **Dependencies:** None.
- **Integration role:** Retro-computing media support.
- **Risks/study notes:** Simple signatures; limited family coverage.

### `sources/base-system/file/magic/Magdir/os2`
- **Purpose:** Detect OS/2-related shortcuts/help/message/INI/WarpIN/script formats.
- **Important symbols/config:** URL text patterns, INF/HLP headers, rich OS/2 `MSGF` parser (`os2-msg-info`), WarpIN archive/self-extractor rules, `extproc` scripts.
- **Dependencies:** Ordering-sensitive with generic text/binary/MZ classifiers.
- **Integration role:** Main OS/2 ecosystem coverage.
- **Risks/study notes:** Mixed strict/heuristic rules; self-extracting WarpIN relies on deep offset scans.

### `sources/base-system/file/magic/Magdir/os400`
- **Purpose:** Detect IBM OS/400 SAVF save-file data and infer command/version requirements.
- **Important symbols/config:** EBCDIC marker search in large range plus operation/version bytes.
- **Dependencies:** None.
- **Integration role:** IBM midrange backup artifact recognition.
- **Risks/study notes:** Search-window heuristics may miss unusual SAVF layouts.

### `sources/base-system/file/magic/Magdir/os9`
- **Purpose:** Detect OS-9/6809 and OS-9/68K modules and classify type/language/attributes.
- **Important symbols/config:** Magics `0x87CD` and `0x4AFC`, bitfield decoding of module metadata.
- **Dependencies:** None.
- **Integration role:** Legacy embedded/RTOS binary identification.
- **Risks/study notes:** Historical formats; likely sparse modern validation datasets.

### `sources/base-system/file/magic/Magdir/osf1`
- **Purpose:** Detect OSF/Rose and i386 COFF object signatures.
- **Important symbols/config:** Two minimal numeric checks.
- **Dependencies:** None.
- **Integration role:** Very small legacy OS support.
- **Risks/study notes:** Extremely terse; potential overlap with unrelated COFF-like blobs.

### `sources/base-system/file/magic/Magdir/pack`
- **Purpose:** Disambiguate `PACK`-magic families: Git packfiles, Acorn PackDir, Quake PAK.
- **Important symbols/config:** Uses endianness/version/offset heuristics and subroutine `pak-entry` for table details.
- **Dependencies:** Must coexist with other archive/game/Acorn rules; comments mention collision management.
- **Integration role:** Important conflict-resolution Magdir due to shared 4-byte magic.
- **Risks/study notes:** Collision-prone by nature; guard conditions and ordering are the key correctness mechanism.

### `sources/base-system/file/magic/Magdir/palm`
- **Purpose:** Detect PalmOS PRC/PDB ecosystems (AportisDoc, Mobipocket, zTXT, many app doc types, libs/patches).
- **Important symbols/config:** Core type/creator checks at offset 60; helper `aportisdoc` parses compression/title metadata.
- **Dependencies:** Palm header layout assumptions; text/binary mixed parsing.
- **Integration role:** Broad handheld-era document/app artifact support.
- **Risks/study notes:** Some historical comments note weak guarantees (e.g., header byte assumptions), so false matches are possible.

### `sources/base-system/file/magic/Magdir/parix`
- **Purpose:** Detect PARIX COFF executables/objects.
- **Important symbols/config:** Masked magic `0x8ACE` with CPU/executable/stripped bits.
- **Dependencies:** None.
- **Integration role:** Legacy parallel-computing toolchain detection.
- **Risks/study notes:** Small ruleset; limited contemporary sample availability.

### `sources/base-system/file/magic/Magdir/parrot`
- **Purpose:** Detect Parrot VM bytecode files.
- **Important symbols/config:** `\376PBC\r\n\032\n` plus word size/endian/float ABI/version fields.
- **Dependencies:** None.
- **Integration role:** VM artifact identification.
- **Risks/study notes:** Stable magic, low ambiguity.

### `sources/base-system/file/magic/Magdir/partclone`
- **Purpose:** Detect Partclone image files and report filesystem/size/block-usage metadata.
- **Important symbols/config:** `partclone-image`, version branches `0001`/`0002`, endianness marker (`0xC0DE`/`0xDEC0`).
- **Dependencies:** None.
- **Integration role:** Backup/forensics disk-image classifier.
- **Risks/study notes:** Newer file (2026); future format versions likely need explicit branches.

### `sources/base-system/file/magic/Magdir/pascal`
- **Purpose:** Detect Pascal source/units and a few Pascal-adjacent legacy binary formats.
- **Important symbols/config:** Source heuristic via `(input,`; `PPU` unit marker; `TypeD2/T2` sub-detections.
- **Dependencies:** Text heuristics can overlap with generic plain text.
- **Integration role:** Language and legacy tooling coverage.
- **Risks/study notes:** Source detection is weak/simple; susceptible to incidental matches.

### `sources/base-system/file/magic/Magdir/pbf`
- **Purpose:** Detect OpenStreetMap PBF (`.osm.pbf`).
- **Important symbols/config:** Protobuf header structure check culminating in `OSMHeader`.
- **Dependencies:** None.
- **Integration role:** GIS pipeline artifact detection.
- **Risks/study notes:** Signature is fairly specific; limited ambiguity.

### `sources/base-system/file/magic/Magdir/pbm`
- **Purpose:** Detect Poskanzer “compact bitmap” format variant.
- **Important symbols/config:** Single `0x2a17` short check.
- **Dependencies:** None.
- **Integration role:** Minor bitmap format coverage.
- **Risks/study notes:** Minimal validation context; potential overlap with unrelated binary words.

### `sources/base-system/file/magic/Magdir/pc98`
- **Purpose:** Detect PC-98-era graphics formats (Maki-chan v1/v2, XLD4, Pi).
- **Important symbols/config:** Rich mode decoding for color depth, codec, aspect, system IDs, geometry.
- **Dependencies:** None.
- **Integration role:** Retro image-format specialization.
- **Risks/study notes:** Complex bitfield logic tied to community docs; edge variants may diverge.

### `sources/base-system/file/magic/Magdir/pci_ids`
- **Purpose:** Decode raw PCI vendor/class bytes into human-readable labels.
- **Important symbols/config:** Named decoders `PCI-vendor` and `PCI-class` with selected vendor IDs and class/subclass mappings.
- **Dependencies:** Intended for PCI ROM/config-like data contexts.
- **Integration role:** Adds semantic decode capability rather than file-container detection.
- **Risks/study notes:** Mapping is partial and curated; unknown/reserved paths are common.

### `sources/base-system/file/magic/Magdir/pcjr`
- **Purpose:** Detect PCjr cartridge images.
- **Important symbols/config:** `PCjr` header plus `0x55aa` check at `0x80` or `0x200`.
- **Dependencies:** None.
- **Integration role:** Retro cartridge-image recognition.
- **Risks/study notes:** Very small signature set.

### `sources/base-system/file/magic/Magdir/pdf`
- **Purpose:** Detect PDF/FDF including offset/BOM-prefixed variants and print light metadata.
- **Important symbols/config:** Named helper `pdf` extracts page count (`/Count`) and compression hint (`/Filter/FlateDecode`); multiple entry points (`%PDF-`, newline-prefixed, UTF-8 BOM, searched within first 1KB).
- **Dependencies:** Works with text search engine behavior in magic.
- **Integration role:** Robust PDF catch-all against malformed/prefixed files.
- **Risks/study notes:** `/Count` extraction is heuristic and may not reflect true page count in complex PDFs.

### `sources/base-system/file/magic/Magdir/pdp`
- **Purpose:** Detect PDP-11 APL workspaces and executable/object variants.
- **Important symbols/config:** Multiple octal magics (`0407`, `0410`, etc.) and special handling for `0401` with anti-false-positive guards.
- **Dependencies:** Explicitly coordinated against other Magdir conflicts (`c64`, `mmdf`, Windows `.PNF`).
- **Integration role:** Legacy binary support with collision mitigation.
- **Risks/study notes:** Guard logic is crucial; do not simplify without corpus tests.

### `sources/base-system/file/magic/Magdir/perl`
- **Purpose:** Detect Perl scripts/modules/POD/Storable/Hash::SharedMem artifacts.
- **Important symbols/config:** Many shebang/eval launcher patterns, package/module heuristics with strength tweaks, POD markers, binary format magics.
- **Dependencies:** Text regex engine behavior is central.
- **Integration role:** Comprehensive Perl ecosystem identification.
- **Risks/study notes:** Heuristic module detection balances precision/recall; regex/order changes can shift many results.

### `sources/base-system/file/magic/Magdir/pgf`
- **Purpose:** Detect Progressive Graphics File (PGF) images and report core header properties.
- **Important symbols/config:** `PGF` magic, supported versions, dimensions, levels, compression, channels, color mode map.
- **Dependencies:** None.
- **Integration role:** Specialized raster format support.
- **Risks/study notes:** Good structural parse depth; unknown future color mode codes fall back to numeric output.

