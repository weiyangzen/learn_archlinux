# Research: sources/base-system/file/magic/Magdir/meteorological

Source group: `group-002060-38a37ac635de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/magic/Magdir/linux`
- **Purpose:** Large Linux-focused `file(1)` magic set covering legacy executables, kernel images, swap/hibernate, journals, LVM, RAID, device trees, perf, mlocate/plocate, etc.
- **Important symbols/config:** Extensive offset-based signatures (`HdrS`, `SWAPSPACE2`, `LPKSHHRH`, `LUKS`-like patterns for related formats), many named subrules (`linux-swap`, `linux-hibernate`, `kernel-info`, `lvm2`, `linuxraid`, `kdump-compressed-dump`), frequent `!:mime` and `!:ext`.
- **Dependencies:** Heavy reuse via `use` and cross-Magdir expectations (`./filesystems`, `./compress`, `./msdos`, `./riff`, etc.); relies on `file` operators for arithmetic offsets and bitmasks.
- **Integration role:** Core classifier for Linux ecosystem artifacts; also handles ambiguity ordering via `!:strength` and selective comments about collision precedence.
- **Risks:** High false-positive risk due broad boot-sector heuristics; many legacy/heuristic branches and TODO/GRR comments indicate known edge cases and technical debt.
- **Study notes:** Track the kernel boot-image decision tree first (`HdrS` path vs old kernel path), then storage formats (swap/LVM/RAID/journal), then utility DB formats (mlocate/plocate) for maintainability.

## FILE: `sources/base-system/file/magic/Magdir/lisp`
- **Purpose:** Detect Lisp-family source/bytecode artifacts (generic Lisp/Scheme, Emacs `.elc`, CLISP, Chibi-Scheme, TeXmacs).
- **Important symbols/config:** Keyword searches like `(setq`, `(defun`; Emacs bytecode signatures (`;ELC`, v18 patterns), Chibi header `\a\achibi\n`.
- **Dependencies:** Pure local matching; minor reliance on regex behavior and MIME/extension tagging.
- **Integration role:** Text/code language detection plus bytecode/image detection for Lisp tooling.
- **Risks:** Source detection is heuristic and can miss unusual Lisp styles or collide with similarly parenthesized text.
- **Study notes:** Emacs v18 split-regex workaround is intentional (parser limit); keep that pattern when editing.

## FILE: `sources/base-system/file/magic/Magdir/llvm`
- **Purpose:** Identify LLVM bitcode/IR and related wrappers/compression markers.
- **Important symbols/config:** `llvm`, `llvc*`, `CPCH`, wrapper magic `0x0b17c0de`, IR magic `BC\xc0\xde`.
- **Dependencies:** No cross-file `use`; self-contained.
- **Integration role:** Fast identification of LLVM intermediate artifacts and target CPU hints.
- **Risks:** Wrapper CPU interpretation comment (“Mach-O ABI values?”) suggests uncertainty in semantic labeling.
- **Study notes:** Distinguish textual wrapper tags (`llvc*`) from binary bitcode markers (`BC\xc0\xde`).

## FILE: `sources/base-system/file/magic/Magdir/locoscript`
- **Purpose:** Detect LocoScript document generations (1–4, PC, Professional).
- **Important symbols/config:** Fixed string signatures (`JOY...`, `DOC...`) at offset 0.
- **Dependencies:** None.
- **Integration role:** Narrow legacy document recognition.
- **Risks:** Minimal parsing depth; only header-level identification.
- **Study notes:** Straight signature table, low maintenance.

## FILE: `sources/base-system/file/magic/Magdir/lua`
- **Purpose:** Detect Lua scripts and Lua bytecode versions.
- **Important symbols/config:** Shebang variants (`/usr/bin/lua`, `env lua`, `flua`), bytecode magic `\033Lua`, version byte map through `0x55` (Lua 5.5).
- **Dependencies:** None beyond core magic operators.
- **Integration role:** Language/runtime artifact detection across source and compiled chunks.
- **Risks:** Shebang matching limited to listed interpreter paths; unusual launchers may miss.
- **Study notes:** Version table is current-looking; update when Lua adds new bytecode version tags.

## FILE: `sources/base-system/file/magic/Magdir/luks`
- **Purpose:** Detect and describe LUKS encrypted volume headers (v1/v2).
- **Important symbols/config:** Magic `LUKS\xba\xbe`, version dispatch to `luks-v1`/`luks-v2`, detailed fields (cipher, hash, UUID, key slots, JSON area).
- **Dependencies:** Internal `use` chaining (`luks-slot`); no external rule dependencies.
- **Integration role:** Security/storage identification with rich metadata output for forensic workflows.
- **Risks:** Exposes lots of parsed header details; malformed headers may still partially match.
- **Study notes:** v2 metadata parsing is offset-heavy and anchored around 0x1000 JSON start.

## FILE: `sources/base-system/file/magic/Magdir/m4`
- **Purpose:** Detect M4/autoconf-style macro scripts.
- **Important symbols/config:** `dnl` + anchored `^dnl `, `AC_DEFUN([` patterns; strength adjustment.
- **Dependencies:** None.
- **Integration role:** Build-system text classification.
- **Risks:** Text heuristics can collide with non-M4 files containing these tokens.
- **Study notes:** Anchored follow-up regex is key to reducing accidental hits.

## FILE: `sources/base-system/file/magic/Magdir/mach`
- **Purpose:** Mach-O detection and CPU/subtype/filetype decoding.
- **Important symbols/config:** `mach-o-cpu` decoder, ABI class bits (32/64/64_32), filetype values, flag bitfield dump, magic `0xfeedface` endian forms.
- **Dependencies:** Uses shared helpers like `display-coff` elsewhere indirectly by ecosystem; internally self-contained with named rules.
- **Integration role:** Primary Mach-O classifier for Apple binaries where fat binaries are handled in `cafebabe`.
- **Risks:** Complex subtype matrix; some comments note extension duplication/limitations for multi-arch files.
- **Study notes:** Keep precedence and `!:strength +1` behavior in mind to avoid clashes with nearby binary formats.

## FILE: `sources/base-system/file/magic/Magdir/macintosh`
- **Purpose:** Broad classic Macintosh formats: BinHex, StuffIt, MacBinary, HFS/HFS+, Apple type/creator maps, SAS/SPSS, BOM.
- **Important symbols/config:** Named rules `binhex`, `mac-bin`, `apple-type`, `apple-creator`, `hfsplus`; many Apple metadata tags and date arithmetic offsets.
- **Dependencies:** Uses internal helper rules and relies on broader `file` date arithmetic behavior.
- **Integration role:** Legacy Mac archive/filesystem/container detection and descriptive metadata expansion.
- **Risks:** Many weak/disabled historical matches; MacBinary pre-magic ambiguity remains difficult.
- **Study notes:** MacBinary path has many guard checks to suppress false positives; preserve those gates.

## FILE: `sources/base-system/file/magic/Magdir/macos`
- **Purpose:** Minimal detection of MacOS Alias file.
- **Important symbols/config:** Single fixed string `book...mark...`.
- **Dependencies:** None.
- **Integration role:** Narrow modern macOS artifact recognition.
- **Risks:** Very specific; likely low coverage beyond exact alias format.
- **Study notes:** Simple rule, easy to maintain.

## FILE: `sources/base-system/file/magic/Magdir/magic`
- **Purpose:** Detect `file(1)` magic source fragments and compiled `.mgc` files.
- **Important symbols/config:** `magic-fragment` helper, checks for comment/separator/RCS patterns, compiled magic signature `0xF11E041C` with endian variants.
- **Dependencies:** Self-referential to `file` grammar conventions; internal `use` chaining.
- **Integration role:** Bootstraps identification of its own rule files and binaries.
- **Risks:** Many heuristics to avoid misclassifying scripts; fragile if source style changes.
- **Study notes:** Good example of defensive text detection with layered gates.

## FILE: `sources/base-system/file/magic/Magdir/mail.news`
- **Purpose:** Mail/news-related text and container detection (RFC822/news/mailbox/TNEF/Cyrus/Dovecot/JAM/etc.).
- **Important symbols/config:** Header-line probes (`From:`, `Path:`, `Received:`), mbox `From `, TNEF `0x223E9F78`, MIME tags.
- **Dependencies:** Mostly local; complements `mmdf`.
- **Integration role:** Core messaging artifact detection across text and binary encapsulations.
- **Risks:** Header-based text heuristics can overmatch generic text files starting with common mail headers.
- **Study notes:** Ordering is important: early broad mail headers vs more specific binary formats.

## FILE: `sources/base-system/file/magic/Magdir/make`
- **Purpose:** Detect makefile variants (generic, BSD make, automake).
- **Important symbols/config:** Regex on common targets/variables and BSD directives (`.BEGIN`, `.include`), with negative strength offsets.
- **Dependencies:** None.
- **Integration role:** Build-script language classification.
- **Risks:** Heuristic keyword matching may catch unrelated config/text snippets.
- **Study notes:** Strength reductions intentionally prevent overpowering more specific grammars.

## FILE: `sources/base-system/file/magic/Magdir/map`
- **Purpose:** Geospatial/device map formats, especially Garmin containers/subfiles, FIT activity, TomTom, Garmin firmware/update records.
- **Important symbols/config:** Named helpers (`garmin-map`, `garmin-fat`, `garmin-date`, `garmin-entry`), MBR-like checks with extra Garmin signatures.
- **Dependencies:** Uses indirect parsing and cross-format checks (e.g., possible embedded ZIP/bitmap via other magic logic).
- **Integration role:** Deep parser-like identification for Garmin ecosystem binaries.
- **Risks:** Complex and collision-prone because many formats mimic boot-sector/partition signatures.
- **Study notes:** Understand top-level split: FIT, full IMG map container, subfile headers, then update package (`KpGr`).

## FILE: `sources/base-system/file/magic/Magdir/maple`
- **Purpose:** Maple software artifacts (`.lib`, `.hdb`, help/worksheet variants, legacy formats).
- **Important symbols/config:** Versioned library signatures (`MVR4`, `MVR5`, `M7R0`), help DB gates, several text/binary worksheet patterns.
- **Dependencies:** None.
- **Integration role:** Scientific computing file identification.
- **Risks:** Several “something”/legacy weak signatures; potential overlap with unrelated binary blobs.
- **Study notes:** HDB branch includes explicit anti-false-positive checks against xBase CDX.

## FILE: `sources/base-system/file/magic/Magdir/marc21`
- **Purpose:** Detect MARC21 bibliographic family records.
- **Important symbols/config:** Leader position checks (`20..21 == 45`), regex by record class (Bibliographic/Authority/Holdings/etc.), non-conforming marker.
- **Dependencies:** None.
- **Integration role:** Library metadata interchange classification.
- **Risks:** Requires structural assumptions in leader; malformed-but-valid edge cases may be labeled non-conforming.
- **Study notes:** Regex encoding of leader semantics is concise and standards-driven.

## FILE: `sources/base-system/file/magic/Magdir/mathcad`
- **Purpose:** Detect Mathcad documents.
- **Important symbols/config:** Single signature `.MCAD\t`.
- **Dependencies:** None.
- **Integration role:** Legacy engineering document identification.
- **Risks:** Very narrow detection only.
- **Study notes:** Minimal rule set.

## FILE: `sources/base-system/file/magic/Magdir/mathematica`
- **Purpose:** Detect Mathematica notebooks/binaries and MATLAB MAT files (v5 and v4 branch).
- **Important symbols/config:** `wolfram` helper, multiple notebook preambles, MATLAB header parsing including endian/version/platform, named `matlab4` decoder.
- **Dependencies:** Internal `use` to `matlab4`; relies on arithmetic checks to suppress false positives.
- **Integration role:** Scientific data/notebook detection hub across Wolfram and MATLAB artifacts.
- **Risks:** Large heuristic surface; comments show many exclusions for firmware/random binaries.
- **Study notes:** Treat MATLAB v4 branch as defensive filtering pipeline before final label.

## FILE: `sources/base-system/file/magic/Magdir/matroska`
- **Purpose:** Detect EBML-based WebM/Matroska.
- **Important symbols/config:** EBML ID `0x1a45dfa3`, DocType probe for `webm` or `matroska`.
- **Dependencies:** None.
- **Integration role:** Media container identification.
- **Risks:** Limited metadata extraction; just top-level container type.
- **Study notes:** Compact and robust signature chain.

## FILE: `sources/base-system/file/magic/Magdir/mcrypt`
- **Purpose:** Detect mcrypt encrypted payloads (2.5 and 2.2 formats).
- **Important symbols/config:** Header `\0m\3` / `\0m\2`, algorithm/mode/keymode decoding tables.
- **Dependencies:** None.
- **Integration role:** Legacy crypto artifact recognition.
- **Risks:** Obsolete ecosystem; sparse samples may leave some mappings under-validated.
- **Study notes:** 2.2 branch is table-driven; 2.5 branch parses strings.

## FILE: `sources/base-system/file/magic/Magdir/measure`
- **Purpose:** Measurement/scientific acquisition files: DIY-Thermocam, Becker & Hickl PMS (`.sdt`), ASAM MDF.
- **Important symbols/config:** Thermocam checker/parser split with offset checks for Lepton variants; MDF header `MDF     ` plus version regex.
- **Dependencies:** Internal `use` chaining (`diy-thermocam-checker` -> parser).
- **Integration role:** Specialized instrumentation data detection.
- **Risks:** Thermocam relies on fixed offsets/sanity values; truncated captures may fail.
- **Study notes:** Good example of validating before labeling (checker rule).

## FILE: `sources/base-system/file/magic/Magdir/mercurial`
- **Purpose:** Detect Mercurial bundle files and compression type.
- **Important symbols/config:** `HG10` plus `UN`/`GZ`/`BZ`.
- **Dependencies:** None.
- **Integration role:** VCS exchange artifact identification.
- **Risks:** Old bundle format focus.
- **Study notes:** Extremely straightforward signature mapping.

## FILE: `sources/base-system/file/magic/Magdir/metastore`
- **Purpose:** Detect metastore data files.
- **Important symbols/config:** `MeTaSt00r3` magic and version bequad.
- **Dependencies:** None.
- **Integration role:** Niche application data recognition.
- **Risks:** No deeper structural validation.
- **Study notes:** Single-format rule.

## FILE: `sources/base-system/file/magic/Magdir/meteorological`
- **Purpose:** Meteorological formats: RINEX classes, GRIB editions, BUFR editions.
- **Important symbols/config:** RINEX markers at fixed offsets with subtype tokens (`XXRINEX*`), GRIB/BUFR edition byte checks, MIME tags.
- **Dependencies:** None.
- **Integration role:** Weather/nav-science data detection.
- **Risks:** Depends on strict header placement; variant encoders could evade detection.
- **Study notes:** RINEX subtype mapping is explicit and useful for downstream routing.

## FILE: `sources/base-system/file/magic/Magdir/microfocus`
- **Purpose:** Detect Micro Focus COBOL data/index files.
- **Important symbols/config:** Two DAT header variants and IDX structural markers.
- **Dependencies:** None.
- **Integration role:** Enterprise legacy data recognition.
- **Risks:** Minimal semantic checks beyond a couple of offsets.
- **Study notes:** Keep as narrow signature matcher.

## FILE: `sources/base-system/file/magic/Magdir/mime`
- **Purpose:** Generic detection of MIME-encoded header content lines.
- **Important symbols/config:** `Content-Type:` probes, echoing parsed value.
- **Dependencies:** None.
- **Integration role:** Fallback text classification when file begins with MIME header fields.
- **Risks:** Can overmatch plain text snippets containing such headers.
- **Study notes:** Intentionally broad and simple.

## FILE: `sources/base-system/file/magic/Magdir/mips`
- **Purpose:** Detect MIPS ECOFF/COFF/Ucode binaries across endian/ISA generations.
- **Important symbols/config:** `display-mips-ecoff` helper, machine IDs for MIPS I/II/III variants, fallback to `display-coff`.
- **Dependencies:** External named rule `display-coff` (defined elsewhere in magic corpus).
- **Integration role:** Architecture-specific executable/object recognition.
- **Risks:** Legacy format complexity and endian permutations increase maintenance burden.
- **Study notes:** Distinguish ECOFF executable (`opt header size 56`) vs COFF object (`opt header size 0`).

## FILE: `sources/base-system/file/magic/Magdir/mirage`
- **Purpose:** Detect Mirage assembler `m.out` executable.
- **Important symbols/config:** Single numeric magic `31415`.
- **Dependencies:** None.
- **Integration role:** Very niche executable recognition.
- **Risks:** Extremely weak if random data begins with same long value.
- **Study notes:** Candidate for stronger secondary checks if samples exist.

## FILE: `sources/base-system/file/magic/Magdir/misctools`
- **Purpose:** Misc Unix/tool formats: iCalendar/vCalendar, vCard, minidumps, libtool `.la/.lo`, abook, etc.
- **Important symbols/config:** Complex calendar/vCard parsers with VERSION/line-ending checks; minidump `MDMP` parser with fields; MIME/ext tagging.
- **Dependencies:** None direct; complements other text-format Magdir entries.
- **Integration role:** Catch-all for common utility artifacts not tied to one domain.
- **Risks:** Text-based detection has standards-vs-real-world tolerance tradeoffs; many compatibility exceptions.
- **Study notes:** Calendar and vCard branches include explicit RFC compliance diagnostics, useful for quality checks.

## FILE: `sources/base-system/file/magic/Magdir/mkid`
- **Purpose:** Detect `mkid(1)` binary tags DB.
- **Important symbols/config:** Magic `\311\304` plus short version.
- **Dependencies:** None.
- **Integration role:** Source-index tool artifact recognition.
- **Risks:** Endianness uncertainty noted in comments.
- **Study notes:** Rule is short and dated.

## FILE: `sources/base-system/file/magic/Magdir/mlssa`
- **Purpose:** Detect MLSSA data files.
- **Important symbols/config:** Header `0xffffabcd`, plus algorithm and sample count fields.
- **Dependencies:** None.
- **Integration role:** Niche signal analysis data identification.
- **Risks:** No deep validity checks beyond header/fields.
- **Study notes:** Clean, compact binary signature.

## FILE: `sources/base-system/file/magic/Magdir/mmdf`
- **Purpose:** Detect MMDF mailbox format.
- **Important symbols/config:** Starts with four `^A` and searches for later `From ` lines; MIME/ext tagging.
- **Dependencies:** Complements `mail.news` mbox handling.
- **Integration role:** Legacy mailbox variant classification.
- **Risks:** Signature can collide with non-mail binary data; rule already adds guard search to reduce this.
- **Study notes:** Strength/ordering comments indicate historical collisions with unrelated image/disk formats.

## FILE: `sources/base-system/file/magic/Magdir/modem`
- **Purpose:** Modem/fax/voice file formats (Digifax, raw G3 fax, PVF/RMD, Brooktrout fax).
- **Important symbols/config:** Multiple raw G3 heuristics with many anti-false-positive exclusions; PVF/RMD textual magics.
- **Dependencies:** Cross-awareness of other Magdir conflicts (images/audio/macbinary).
- **Integration role:** Telephony/fax data recognition where signatures are weak/noisy.
- **Risks:** Raw G3 detection is inherently collision-prone; many exclusions imply fragile balance.
- **Study notes:** Preserve the exclusion chain order when editing, as it is the main precision mechanism.

## FILE: `sources/base-system/file/magic/Magdir/modulefile`
- **Purpose:** Detect environment modules modulefile scripts.
- **Important symbols/config:** Header `#%Module`.
- **Dependencies:** None.
- **Integration role:** HPC/dev environment script classification.
- **Risks:** Only detects canonical header presence.
- **Study notes:** Minimal and precise.

## FILE: `sources/base-system/file/magic/Magdir/motorola`
- **Purpose:** Motorola 68K/88K formats plus Atari executable variants and S-records.
- **Important symbols/config:** COFF/BCS magics, Atari headers (`0x601A/0x601B`), rich Atari metadata extraction, `S0` S-record text marker.
- **Dependencies:** Uses `display-coff` helper for one COFF object branch.
- **Integration role:** Legacy CPU/toolchain binary recognition.
- **Risks:** Multiple overlapping Atari signatures; potential ambiguity among closely related 68k formats.
- **Study notes:** Two Atari branches exist (contiguous/non-contig and extended program format); keep both for compatibility.

## FILE: `sources/base-system/file/magic/Magdir/mozilla`
- **Purpose:** Mozilla-specific artifacts: XUL fastload, `mozLz4*` compressed JSON-ish data, `omni.ja` archives.
- **Important symbols/config:** `XPCOM\nMozFASL`, `mozLz40\0` + decompressed size, zip central dir marker at offset 4 for `.ja`.
- **Dependencies:** Leverages generic ZIP handling conceptually; local rules assign MIME/ext.
- **Integration role:** Browser profile/cache/resource artifact detection.
- **Risks:** Non-standard LZ4 wrapper means decompression tool compatibility is uneven; comments note this.
- **Study notes:** Distinguish typo-like `mozLz4a` bookmark signature from canonical `mozLz40\0` rule.

