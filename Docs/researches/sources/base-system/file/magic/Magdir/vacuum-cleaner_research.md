# Research: sources/base-system/file/magic/Magdir/vacuum-cleaner

Source group: `group-002063-4cfd3fcf67f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Magdir/vacuum-cleaner`
- **Purpose:** Detects LG VR62/63/64 robot vacuum map block files (`MAPDATA...blk`) with a strict fixed-layout header and size assumptions.
- **Important symbols/config:** Chained `lelong` checks at offsets `0..40` validate expected constants (`1,100,10000,50,50000,100,1000,...`), prints used map area from offset `32`, and classifies trailer value at `136040` (`-1/0/>0/<-1`).
- **Dependencies/integration:** Pure magic rules; no `use` indirection. Integrates as a niche binary detector in `file(1)`.
- **Risks:** Very rigid constants/offsets can reject legit firmware variants; “spurious map data” labels are heuristic.
- **Study notes:** Good candidate for corpus validation with multiple VR6xxx generations and altered map sizes.

## `Magdir/varied.out`
- **Purpose:** Legacy catch-all for assorted executable/object/profiler formats (Perkin-Elmer, AMD 29K, Cray, Ultrix core, PEF, AVR `avaobj`, GNU `gmon`, Harbour, ST40).
- **Important symbols/config:** Mostly one-shot signatures at offset `0`; selective follow-up fields (e.g., `gmon` version, Harbour `leshort` version).
- **Dependencies/integration:** Standalone rules that backstop architecture-specific Magdir files.
- **Risks:** Broad historical signatures can overlap with unrelated binaries; low structural validation in some entries.
- **Study notes:** Useful as “misc legacy” bucket; consider whether any entries now belong in more specific Magdir categories.

## `Magdir/varied.script`
- **Purpose:** Detects interpreter-style scripts and distinguishes text vs binary payload shebang cases, including `/usr/bin/env` forms.
- **Important symbols/config:** `#![` special-case for Rust source (`!:ext rs`), `string/wt` and `string/wb` branches, regex for `/usr/bin/env` with optional `-[Si0]`, strength tuning (`/2`, `/3`).
- **Dependencies/integration:** Relies on text/binary regex modes and `string/T` extraction to print interpreter token.
- **Risks:** Shebang parsing is permissive; can misclassify unusual first lines or binary blobs with accidental prefixes.
- **Study notes:** Check interactions with other script detectors to confirm desired precedence.

## `Magdir/vax`
- **Purpose:** Identifies VAX APL workspaces, BSD VAX `a.out`, and VAX COFF executables.
- **Important symbols/config:** `lelong` APL magics (`0101557`, `0101556`), `a.out` magic `0420` with strip check, COFF magics `0570/0575` plus section count/date/version.
- **Dependencies/integration:** Uses `ledate` formatting and standard COFF field offsets.
- **Risks:** Old 32-bit little-endian executable spaces are collision-prone; comments already note overlap concerns handled elsewhere.
- **Study notes:** Confirm current split with `aout` Magdir still avoids regressions.

## `Magdir/vicar`
- **Purpose:** Detects VICAR image and VICAR label files used in JPL imaging workflows.
- **Important symbols/config:** `LBLSIZE=` header, data-type string at offset `32` (`BYTE/HALF/FULL/REAL/DOUB/COMPLEX`), `SFDU_LABEL` at offset `43`.
- **Dependencies/integration:** Simple string matching; no auxiliary names.
- **Risks:** Minimal validation beyond fixed strings could accept malformed text headers.
- **Study notes:** If precision is needed, additional label syntax checks could reduce false positives.

## `Magdir/virtual`
- **Purpose:** Large virtualization disk/suspend detector set (VHD/VHDX/QCOW/QED/VDI/VMware/Bochs/Parallels/libvirt/QEMU replay/VirtualBox NVRAM).
- **Important symbols/config:** Core signatures like `conectix`, `vhdxfile`, `QFI\xFB`, `QED\0`, `VMDK/KDMV`; helper names `vhdx-id`, `vhdx-id-hex`, `virtualbox-nvram`; many metadata fields, offsets, and sanity checks.
- **Dependencies/integration:** Heavy use of `use`/`name`, indirect offsets `(0x10048.q)`, and MIME/ext annotations; integrates across multiple VM ecosystems.
- **Risks:** High complexity and deep offset walking increase maintenance burden; heuristic warnings (`INVALID`, `NO Log Signature`) may trigger on damaged but valid edge cases.
- **Study notes:** High-value target for fixture-based regression tests across vendor/version variants.

## `Magdir/virtutech`
- **Purpose:** Detects Virtutech CRAFF compressed random-access files.
- **Important symbols/config:** Magic `\211\277\036\203`, version at `>4`, compression mode at `>20` (`0/1/2`), cleanliness flag at `>24`.
- **Dependencies/integration:** Standalone endian-aware numeric parsing.
- **Risks:** Small rule set; typo-like output string (`bzipp2ed`) suggests historical artifact.
- **Study notes:** Verify label strings and compression naming against surviving CRAFF docs/tools.

## `Magdir/visx`
- **Purpose:** Identifies VISX image/data files and subtype codes.
- **Important symbols/config:** Base `short 0x5555`, subtype byte at offset `2` mapped to many semantic labels (scalar/vector/graph/text/etc.).
- **Dependencies/integration:** Simple subtype dispatch from one marker.
- **Risks:** Weak structural checks beyond first 3 bytes; subtype map may be incomplete/outdated.
- **Study notes:** Good candidate for corroboration with sample corpus to validate rare subtype labels.

## `Magdir/vms`
- **Purpose:** Experimental detection of VMS VAX and Alpha executables, with optional self-extracting ZIP marker hints.
- **Important symbols/config:** VAX starts with `\xb0\0\x30\0`; Alpha path checks `belong 0x03000000` + `ubelong 0xec020000`; optional `PK\003\004` at large offsets.
- **Dependencies/integration:** Heuristic binary-header matching.
- **Risks:** Comment notes over-broad Alpha test already catches non-target files.
- **Study notes:** Needs stricter structural fields to reduce false positives.

## `Magdir/vmware`
- **Purpose:** Detects VMware NVRAM files.
- **Important symbols/config:** Single `belong 0x4d52564e`.
- **Dependencies/integration:** Standalone signature.
- **Risks:** Very weak on its own (single 4-byte magic).
- **Study notes:** Could be merged with richer virtualization context checks if false positives appear.

## `Magdir/vorbis`
- **Purpose:** Handles Ogg container family detection and detailed identification of Vorbis/Opus and other Ogg payloads (FLAC/Theora/Kate/Skeleton/Speex/OGM).
- **Important symbols/config:** `OggS` framing, stream-type tags at offset `28`, MIME switching per codec, channel/rate/bitrate reporting, indirect offset parsing for Vorbis comment header.
- **Dependencies/integration:** Uses container-first branching and multiple MIME assignments; relies on nuanced offset arithmetic.
- **Risks:** Comments note known limitations with prepended ID3 and search-relative offsets; many conditional branches are brittle.
- **Study notes:** Valuable but complex; regression tests should include mixed Ogg payloads and malformed packets.

## `Magdir/vxl`
- **Purpose:** Detects VXL binary I/O data files (computer vision library ecosystem).
- **Important symbols/config:** `lelong 0x472b2c4e` at offset `2`, schema version from offset `0`.
- **Dependencies/integration:** Small two-field check.
- **Risks:** Sparse validation may collide with arbitrary binaries.
- **Study notes:** Add optional structural checks if sample files reveal stable extra markers.

## `Magdir/warc`
- **Purpose:** Detects WARC web-archive files and Internet Archive ARC files.
- **Important symbols/config:** `WARC/` plus version extraction, MIME `application/warc`; ARC via `filedesc://` and newline-based version char search.
- **Dependencies/integration:** Uses short bounded `search`.
- **Risks:** Text-header based detection can be spoofed easily.
- **Study notes:** Sufficient for identification; not suitable as authenticity check.

## `Magdir/weak`
- **Purpose:** Placeholder for intentionally disabled weak signatures that are prone to misclassification.
- **Important symbols/config:** All entries commented out (e.g., CGM, face format).
- **Dependencies/integration:** None active by default.
- **Risks:** Enabling these broadly would increase false positives.
- **Study notes:** Serves as policy documentation for “too-weak-to-enable” patterns.

## `Magdir/web`
- **Purpose:** Detects HDT RDF binary files and Adblock Plus rule files.
- **Important symbols/config:** `$HDT\x01` with MIME/ext `hdt`; Adblock entry uses `[Adblock Plus` prefix, version extraction via regex/search.
- **Dependencies/integration:** Combines binary and text rule detection in one Magdir file.
- **Risks:** Adblock text detection may collide with arbitrary files containing same heading format.
- **Study notes:** HDT signature looks strong; Adblock branch may benefit from additional line-structure checks.

## `Magdir/webassembly`
- **Purpose:** Detects WebAssembly binaries and distinguishes MVP modules vs component format markers.
- **Important symbols/config:** Magic `\0asm`, version at offset `4` (`=1` MVP, `=0x1000d` component), MIME/ext `application/wasm`, `wasm`.
- **Dependencies/integration:** Straightforward little-endian version decode.
- **Risks:** Minimal risk; signature is strong.
- **Study notes:** Keep version mapping current as component format evolves.

## `Magdir/windows`
- **Purpose:** Massive Windows-focused detector suite covering many binary/text formats (DBX/NK2 dumps, EVTX/ETL, LNK, PST/OST/PAB, INF/INI/ADM/PNF, WIM/ESD, OneNote, XBF, and many others).
- **Important symbols/config:** Extensive use of magic constants, offset field decoding, helper names (`trace-etl`, `help-ver-date`, `windows-adm`, `PreCompiledInf`, `wim-archive`, etc.), MIME/ext tagging, and conditional branches.
- **Dependencies/integration:** Deeply integrated with other Magdir categories via indirect parsing and `use`; acts as a high-volume classifier for Windows ecosystem artifacts.
- **Risks:** High false-positive/false-negative risk in heuristic-heavy branches (especially INI/INF regex and historical formats), complex control flow is maintenance-heavy.
- **Study notes:** Prioritize test coverage for high-impact branches (`.lnk`, `.evtx`, `.wim`, registry text/binary, `.pnf`) and verify ordering interactions with `archive`, `ole2compounddocs`, and `msdos` rules.

## `Magdir/wireless`
- **Purpose:** Detects CRDA wireless regulatory database files.
- **Important symbols/config:** `RGDB` + version marker (`belong 19` => “Version 1”).
- **Dependencies/integration:** Minimal standalone signature.
- **Risks:** Narrow version check may reject future versions.
- **Study notes:** Consider generalized version output instead of fixed equality for forward compatibility.

## `Magdir/wordprocessors`
- **Purpose:** Broad detector set for legacy and modern word-processing/publishing formats (WordPerfect/Corel ecosystem, Works, Publisher, PageMaker, HWP, Ichitaro, Scribus, FreeMind/Freeplane, StarOffice gallery, etc.).
- **Important symbols/config:** Strong reliance on `\xffWPC` family dispatch (`product` + `filetype` bytes), many subtype mappings and ext/MIME outputs; helper names like `PageMaker`.
- **Dependencies/integration:** Interacts with `ole2compounddocs` for embedded variants; mixes binary signatures and XML/text starts.
- **Risks:** Very large branch table with legacy assumptions; subtype ambiguities and comments indicate unresolved recursion/edge cases.
- **Study notes:** Corel/WordPerfect branch deserves dedicated fixtures by `product/filetype` matrix; verify MIME/ext choices for ambiguous older formats.

## `Magdir/wsdl`
- **Purpose:** Detects PHP SOAP WSDL cache files and prints metadata strings.
- **Important symbols/config:** Header `wsdl`, version byte, creation `ledate`, then chained length-prefixed strings (`uri`, `source`, `target_ns`) guarded by `<0x7fffffff`.
- **Dependencies/integration:** Depends on `pstring/l` and careful relative-pointer chaining.
- **Risks:** Pointer-chain parsing can break on truncated/corrupt cache blobs.
- **Study notes:** Good example of defensive bounds checks in magic rules.

## `Magdir/x68000`
- **Purpose:** Detects Yanagisawa PIC image files for Sharp X68000-family ecosystems.
- **Important symbols/config:** Starts `PIC`, then search-based structure checks (`0x1A`, `0x00`), model nibble mapping (X68000/PC-88VA/FM-TOWNS/MAC/Generic), dimensions/colors.
- **Dependencies/integration:** Uses multi-stage `search` with relative offsets.
- **Risks:** Search-driven parsing can be fragile if sentinel bytes appear in unrelated payloads.
- **Study notes:** Validate against diverse PIC samples to confirm offset assumptions.

## `Magdir/xdelta`
- **Purpose:** Detects xdelta patch generations and VCDIFF diffs.
- **Important symbols/config:** Distinct textual magics `%XDELTA%`, `%XDZ000%`..`%XDZ004%`; binary VCDIFF magic `\xD6\xC3\xC4\x00`.
- **Dependencies/integration:** Simple signature mapping.
- **Risks:** Low complexity; limited metadata output.
- **Study notes:** Straightforward and stable.

## `Magdir/xenix`
- **Purpose:** Detects multiple Microsoft Xenix-related object/executable/archive formats, including OMF-like 8086 relocatables and `x.out` variants with endian/cpu/os decoding.
- **Important symbols/config:** Complex branching around `0x206` headers, named subparser `microsoft-x.out`, flag masks for binary type/OS/CPU, plus legacy/folklore entries.
- **Dependencies/integration:** Heavy bitmask logic, `use` calls, and endian-mode handling; comments document known collisions and historical uncertainty.
- **Risks:** High ambiguity and collision potential (explicitly noted); some entries marked probable/wrong (`FIXME`).
- **Study notes:** High-priority cleanup candidate: isolate reliable signatures, demote/disable folklore rules, expand fixtures from known Xenix/Windows386 binaries.

## `Magdir/xilinx`
- **Purpose:** Detects Xilinx FPGA artifacts: `.bit`, raw bitstreams, AXLF/xclbin, and Xilinx boot images.
- **Important symbols/config:** `.bit` sync/header chain with Pascal strings (`pstring/H`), raw stream `0xaa995566`, `xclbin2` metadata fields (size/date/shell/UUID/sections), boot image markers at offsets `0x20/0x24` with encryption and platform decoding.
- **Dependencies/integration:** Combines multiple modern and legacy Xilinx formats with MIME tagging for boot image variants.
- **Risks:** Deep chained offsets in `.bit` parsing can fail on nonstandard encoders; boot-image classification assumes fixed header locations.
- **Study notes:** Strong practical value for FPGA workflows; verify against recent AMD/Xilinx tool outputs.

## `Magdir/xo65`
- **Purpose:** Detects `xo65` objects/libraries, `o65` objects/executables, and `sim65` executables from cc65 ecosystem.
- **Important symbols/config:** Distinct 4–5 byte magics, version fields, and capability flags (debug info, CPU 6502/65816/65C02, alignment, relocation width).
- **Dependencies/integration:** Compact bitmask decoding.
- **Risks:** Low; signatures are specific.
- **Study notes:** Nicely structured compact parser; easy to maintain.

## `Magdir/xwindows`
- **Purpose:** Detects assorted X11/X ecosystem formats (compiled XKB keymaps, xfsdump, Jaleo XFS, Xcursor, XBM).
- **Important symbols/config:** `mkx/xkm` byte-order split, `xFSdump0`, `Xcur` plus version fields, and regex-based XBM dimension extraction.
- **Dependencies/integration:** Mixes binary and text search/regex detection.
- **Risks:** XBM text heuristics can match crafted C headers; otherwise moderate.
- **Study notes:** Ensure XBM rule ordering does not overshadow generic C-source detection undesirably.

## `Magdir/yara`
- **Purpose:** Detects YARA 3.x compiled rule sets.
- **Important symbols/config:** `YARA` + size/version checks (`>4 lelong >2047`, version byte `<20`), maps known version-byte values (3.3.0/3.4.0/3.5.0) else “development version”.
- **Dependencies/integration:** Standalone compact rule.
- **Risks:** Version mapping is partial and can age quickly.
- **Study notes:** Update version-byte map as YARA compiler evolves.

## `Magdir/zfs`
- **Purpose:** Detects ZFS send-stream snapshot headers for both endian variants and prints stream metadata.
- **Important symbols/config:** Backup magic at offset `8` (big/little forms), version/type decoding, destination/source GUID bytes, dataset name string.
- **Dependencies/integration:** Separate big-endian and little-endian branches with mirrored field parsing.
- **Risks:** Prints GUIDs bytewise and only partial 64-bit interpretation (noted in comments), so metadata readability is limited.
- **Study notes:** Could be improved with full 64-bit formatting helpers if magic language allows.

## `Magdir/zilog`
- **Purpose:** Detects Zilog Z8000 `a.out` object variants.
- **Important symbols/config:** Four `long` magics (`0xe807/0xe808/0xe809/0xe805`) mapped to object/pure/separate/overlay.
- **Dependencies/integration:** Minimal standalone branch.
- **Risks:** Sparse validation beyond first word.
- **Study notes:** Historical/legacy rule; low maintenance footprint.

## `Magdir/zip`
- **Purpose:** Supplemental ZIP parser for central directory/end-of-central-directory based identification and metadata extraction.
- **Important symbols/config:** Named parsers `zipcd`, `zipcompression`, `zipversion`, `ziphost`; parses maker/extract version, host OS, method, DOS timestamp, size; EOCD-at-`-22` plus fallback search.
- **Dependencies/integration:** Heavily modular via `use`; comment says this file is secondary to stronger ZIP logic in `archive`.
- **Risks:** EOCD-at-fixed-tail is fragile with comments/streaming; many edge cases delegated elsewhere.
- **Study notes:** Treat as auxiliary/example logic; primary ZIP behavior likely lives in `Magdir/archive`.

## `Magdir/zyxel`
- **Purpose:** Detects ZyXEL modem voice data files and codec variants.
- **Important symbols/config:** Header `ZyXEL\002`; encoding bits at offset `10` map CELP/ADPCM variants and resync flag.
- **Dependencies/integration:** Simple bitmask parsing.
- **Risks:** Narrow device-era format; low contemporary usage.
- **Study notes:** Stable legacy detector; unlikely to need frequent updates.

