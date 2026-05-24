# Research: sources/base-system/file/magic/Magdir/pgp-binary-keys

Source group: `group-002062-2008cf66867d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/file/magic/Magdir/pgp`
- **Purpose:** Broad OpenPGP detector for armored text, binary packets, secret/subkey material, and algorithm metadata.
- **Key symbols/config:** `name` blocks (`pgp`, `crypto`, `hash`, `key_algo`, `pgpkey`), many fixed packet-byte signatures, MIME/ext (`application/pgp-*`, `.asc`), recursive `use` chains.
- **Dependencies/integration/risk:** Integrates with `pgp-binary-keys` split; heavy RFC4880-era assumptions and heuristic key-size tables can false-positive on random binary blobs; maintenance risk as OpenPGP algorithms evolve.

## `sources/base-system/file/magic/Magdir/pgp-binary-keys`
- **Purpose:** Structural parser for binary OpenPGP certificates/keys (first three packets) rather than simple header checks.
- **Key symbols/config:** CTB old/new style parsing, length decoders (`primary_key_length_*`), key checks (`pgp_binary_key_pk_check`), packet walkers (`sig_or_component_*`), outputs `application/pgp-keys`.
- **Dependencies/integration/risk:** Complements `pgp` file; good grammar-based certainty but only partial parse depth (3 packets), and ignores some valid edge encodings (partial-body/indeterminate in disallowed contexts).

## `sources/base-system/file/magic/Magdir/pkgadd`
- **Purpose:** Detect SysV R4 package datastream.
- **Key symbols/config:** Single literal `# PaCkAgE DaTaStReAm`; MIME `application/x-svr4-package`.
- **Dependencies/integration/risk:** Minimal and stable; weak if variants change banner text.

## `sources/base-system/file/magic/Magdir/plan9`
- **Purpose:** Identify Plan 9 executables/object files by magic numbers.
- **Key symbols/config:** Big-endian longs at offset 0 for CPU families and object variants.
- **Dependencies/integration/risk:** Self-contained; narrow signature set may miss newer Plan 9 toolchain outputs.

## `sources/base-system/file/magic/Magdir/playdate`
- **Purpose:** Detect Playdate console asset formats (`IMG/IMT/STR/AUD/VID/PDZ`).
- **Key symbols/config:** `Playdate ...` headers, compression flag bits, width/height/frame-rate extraction.
- **Dependencies/integration/risk:** Depends on reverse-engineered spec comments; unofficial format drift is primary risk.

## `sources/base-system/file/magic/Magdir/plus5`
- **Purpose:** Detect Plus Five UNIX MUMPS global formats.
- **Key symbols/config:** short magics `0x259/0x25a`, version/name/cell/block metadata.
- **Dependencies/integration/risk:** Old format, possible byte-order ambiguity noted by author.

## `sources/base-system/file/magic/Magdir/pmem`
- **Purpose:** Detect PMDK poolset/pool files and decode metadata.
- **Key symbols/config:** `PMEM` + `POOLSET` / `LOG|BLK|OBJ`, version/compat flags, machine class/endianness/arch, creation time.
- **Dependencies/integration/risk:** Strongly structured; portability risk if PMDK header layout changes.

## `sources/base-system/file/magic/Magdir/polyml`
- **Purpose:** Detect Poly/ML saved state/module files.
- **Key symbols/config:** `POLYSAVE`/`POLYMODU` + version.
- **Dependencies/integration/risk:** Simple and reliable for known prefixes.

## `sources/base-system/file/magic/Magdir/printer`
- **Purpose:** Large detector set for print/plot formats (PostScript/EPS/PJL/PCL/HPGL/Corel RIFF-adjacent printer content).
- **Key symbols/config:** `%!`, DOS EPS binary header, `@PJL`, many device languages, embedded `indirect` parsing into other Magdir modules.
- **Dependencies/integration/risk:** High integration with other magic files via `indirect`; many heuristic skips to avoid false positives; broad scope raises regression risk when adding new rules.

## `sources/base-system/file/magic/Magdir/project`
- **Purpose:** Detect `ftnchek` project files.
- **Key symbols/config:** `FTNCHEK_ P` plus version discriminator.
- **Dependencies/integration/risk:** Narrow and stable.

## `sources/base-system/file/magic/Magdir/psdbms`
- **Purpose:** Detect psdatabase files.
- **Key symbols/config:** masked 32-bit prefix + version/kernel strings.
- **Dependencies/integration/risk:** Explicitly marked as historically too general; false-positive risk remains.

## `sources/base-system/file/magic/Magdir/psl`
- **Purpose:** Detect Public Suffix List (plain and optimized DAFSA forms).
- **Key symbols/config:** ICANN section marker search; `.DAFSA@PSL_` optimized header with version char.
- **Dependencies/integration/risk:** Good targeted heuristics; plain-text search may match unrelated corpora in edge cases.

## `sources/base-system/file/magic/Magdir/pulsar`
- **Purpose:** Detect Pulsar POP3 mailbox cache files.
- **Key symbols/config:** fixed `belong` magic + version fields.
- **Dependencies/integration/risk:** Legacy format; low complexity.

## `sources/base-system/file/magic/Magdir/puzzle`
- **Purpose:** Detect `.puz` crossword files.
- **Key symbols/config:** `ACROSS&DOWN` at offset 2; dimensions/clue count/scrambled flag extraction.
- **Dependencies/integration/risk:** Stable for canonical PUZ layout.

## `sources/base-system/file/magic/Magdir/pwsafe`
- **Purpose:** Detect Password Safe V3 databases.
- **Key symbols/config:** `PWS3`.
- **Dependencies/integration/risk:** V1/V2 intentionally not detected due weak identifiers.

## `sources/base-system/file/magic/Magdir/pyramid`
- **Purpose:** Detect Pyramid 90x executables.
- **Key symbols/config:** legacy long magics with stripped-state check.
- **Dependencies/integration/risk:** Legacy-only and endian ambiguity noted.

## `sources/base-system/file/magic/Magdir/python`
- **Purpose:** Detect Python scripts, `.pyc` across many versions (CPython/PyPy), and NumPy `.npy`.
- **Key symbols/config:** huge historical magic table + modern PEP552 parser (`pyc-pep552`), heuristic text regexes for script-like code, shebangs.
- **Dependencies/integration/risk:** High maintenance due frequent bytecode magic churn; textual heuristics can misclassify generic text/code snippets.

## `sources/base-system/file/magic/Magdir/qt`
- **Purpose:** Detect Qt resource/translation/QML compiled artifacts.
- **Key symbols/config:** RCC XML, `qres`, translator hash pairs, `qv4cdata` with Qt version bytes.
- **Dependencies/integration/risk:** Tied to Qt internal formats; low false-positive risk for binary signatures.

## `sources/base-system/file/magic/Magdir/r`
- **Purpose:** Detect R serialization formats (`RDS` and `RData`).
- **Key symbols/config:** ASCII/binary/XDR branches, version metadata parser (`RDS_binary_version_info`), extensions (`.rds/.rda/.rdata`).
- **Dependencies/integration/risk:** Good structural checks; wording has minor formatting quirks but logic is clear.

## `sources/base-system/file/magic/Magdir/revision`
- **Purpose:** Detect revision-control artifacts (CVS, Git, Mercurial, SVN, Bazaar, Conary).
- **Key symbols/config:** fixed textual/binary headers like `DIRC`, git bundle/pack index, SVN dump preamble.
- **Dependencies/integration/risk:** Broad but straightforward; stale if new VCS formats evolve.

## `sources/base-system/file/magic/Magdir/riff`
- **Purpose:** Very large RIFF ecosystem parser (WAV/AVI/WebP/Corel/etc.) with codec/linktype introspection.
- **Key symbols/config:** `RIFF`/`RIFX` roots, recursive chunk walker (`riff-walk`), extensive codec and subtype tables, many MIME/ext mappings.
- **Dependencies/integration/risk:** Central integration hub (Corel helpers, indirect parsing); high complexity and high regression/false-positive surface, especially offset arithmetic branches.

## `sources/base-system/file/magic/Magdir/ringdove`
- **Purpose:** Detect RingdoveEDA/librnd textual formats and tEDAx exchange files.
- **Key symbols/config:** regex signatures for lihata node roots and tEDAx block types.
- **Dependencies/integration/risk:** Text-regex based; robust for canonical headers, fragile to format spelling variations.

## `sources/base-system/file/magic/Magdir/rpi`
- **Purpose:** Detect Raspberry Pi kernel image containers and EEPROM blobs.
- **Key symbols/config:** nested offset checks for `DTOK`/`RPTL` patterns, EEPROM masked magic `0x55aaF00F`.
- **Dependencies/integration/risk:** Offset-heavy heuristics can be brittle; comments indicate overlap with BIOS-extension-like magic.

## `sources/base-system/file/magic/Magdir/rpm`
- **Purpose:** Detect RPM and delta RPM files with architecture labeling.
- **Key symbols/config:** magic `0xedabeedb`, version fields, arch ID table, `drpm` header path.
- **Dependencies/integration/risk:** Arch table can age; core signature is stable.

## `sources/base-system/file/magic/Magdir/rpmsg`
- **Purpose:** Detect restricted-permission message format (`rpmsg` here).
- **Key symbols/config:** fixed 8-byte binary magic.
- **Dependencies/integration/risk:** Minimal logic, low maintenance.

## `sources/base-system/file/magic/Magdir/rst`
- **Purpose:** Heuristic detection of ReStructuredText.
- **Key symbols/config:** heading underline + author/directive pattern searches; `.rst` extension.
- **Dependencies/integration/risk:** Text heuristic; can miss minimal RST or false-match structured plaintext.

## `sources/base-system/file/magic/Magdir/rtf`
- **Purpose:** Rich Text Format detection with metadata extraction (version, charset, codepage, language), plus Pocket Word and RTFD.
- **Key symbols/config:** `{\\rtf` guard, `rtf-info` named parser, extensive search windows and skip conditions for known false positives.
- **Dependencies/integration/risk:** Complex text parsing with many heuristics; resilient but susceptible to malformed/obfuscated RTF edge cases.

## `sources/base-system/file/magic/Magdir/ruby`
- **Purpose:** Detect Ruby scripts/modules via shebang and code-structure heuristics.
- **Key symbols/config:** shebang variants plus regexes for `require`, `class/module`, `def ... end`.
- **Dependencies/integration/risk:** Heuristic text detection may collide with non-Ruby DSLs.

## `sources/base-system/file/magic/Magdir/rust`
- **Purpose:** Detect Rust compiler metadata files (`.rmeta`) and incremental metadata.
- **Key symbols/config:** `rust\0\0\0` + `\frustc `, `RSIC` header and rustc version pstring.
- **Dependencies/integration/risk:** Bound to rustc internal file formats; version drift possible.

## `sources/base-system/file/magic/Magdir/sc`
- **Purpose:** Detect `sc` spreadsheet files.
- **Key symbols/config:** `Spreadsheet` string at offset 38; MIME set.
- **Dependencies/integration/risk:** Very narrow, likely stable.

## `sources/base-system/file/magic/Magdir/sccs`
- **Purpose:** Detect SCCS archive formats v4/v6.
- **Key symbols/config:** control-A `h` prefix + checksum regex and `\001s ` line; `V6,sum=` branch.
- **Dependencies/integration/risk:** Text-structure based; solid for canonical SCCS files.

## `sources/base-system/file/magic/Magdir/scientific`
- **Purpose:** Mixed scientific formats (crystallography maps/images, GEDCOM, PDB, GDSII, LXT).
- **Key symbols/config:** multiple fixed offsets/signatures, endianness cues, UTF-16 GEDCOM variants.
- **Dependencies/integration/risk:** Heterogeneous and heuristic-heavy; broad coverage but variable confidence across subformats.

## `sources/base-system/file/magic/Magdir/securitycerts`
- **Purpose:** Detect RFC1421 cert text and Java JKS keystore.
- **Key symbols/config:** BEGIN CERTIFICATE strings and `0xedfeedfe` JKS magic.
- **Dependencies/integration/risk:** Simple; PEM text patterns can overlap with other PEM-focused files.

## `sources/base-system/file/magic/Magdir/selinux`
- **Purpose:** Detect SELinux compiled policy modules and source snippets.
- **Key symbols/config:** binary magic `0xf97cff8f`, section offsets, module/base markers; source `policy_module(` and summary tags.
- **Dependencies/integration/risk:** Offset math sensitive to format changes; useful dual binary/source coverage.

## `sources/base-system/file/magic/Magdir/sendmail`
- **Purpose:** Detect sendmail frozen configs and m4 source files.
- **Key symbols/config:** legacy magic (`046`/`0x271c`) plus version regex sanity check; `divert(-1)\n` for m4 templates.
- **Dependencies/integration/risk:** Explicitly guarded against historical false positives but still heuristic.

## `sources/base-system/file/magic/Magdir/sequent`
- **Purpose:** Detect Sequent BALANCE/SYMMETRY binaries.
- **Key symbols/config:** legacy magics with stripped/version metadata; special mitigation for `0x42eb` conflicts.
- **Dependencies/integration/risk:** Legacy niche with collision handling; still overlap-prone with DOS-like signatures.

## `sources/base-system/file/magic/Magdir/sereal`
- **Purpose:** Detect Sereal serialization packets and compression mode.
- **Key symbols/config:** three header variants (`=srl`, UTF-8 forms) + nibble decode (`version`, compression subtype).
- **Dependencies/integration/risk:** Compact and format-specific; low ambiguity.

## `sources/base-system/file/magic/Magdir/sf3`
- **Purpose:** Detect SF3 “Simple File Format Family” container/types and metadata.
- **Key symbols/config:** generic header `\x81SF3...`, type byte dispatch to named parsers (`archive/audio/image/...`), MIME mapping.
- **Dependencies/integration/risk:** Well-structured modular design; depends on spec stability and correct offset formulas in model/text branches.

## `sources/base-system/file/magic/Magdir/sgi`
- **Purpose:** Detect varied SGI/IRIX-related formats (core dumps, PCP archives, Maya, Wingz, mdbm, etc.).
- **Key symbols/config:** numerous fixed magic constants and secondary metadata checks.
- **Dependencies/integration/risk:** Legacy breadth gives coverage but mixed confidence and maintenance burden.

## `sources/base-system/file/magic/Magdir/sgml`
- **Purpose:** Detect XML/HTML/SGML family plus SVG, XHTML, HTA, sitemap, and a few XML app formats.
- **Key symbols/config:** XML prolog and doctype searches, strong MIME priorities, multiple HTML pattern rules.
- **Dependencies/integration/risk:** Extensive text heuristics can overlap with generic XML; strength tuning is key integration mechanism.

## `sources/base-system/file/magic/Magdir/sharc`
- **Purpose:** Detect SHARC architecture files and SHARC COFF binaries.
- **Key symbols/config:** `.SYSTEM` strings and `0x521C` little-endian COFF magic.
- **Dependencies/integration/risk:** Limited scope; mostly stable.

## `sources/base-system/file/magic/Magdir/sinclair`
- **Purpose:** Detect Sinclair QL-related disk/OS/firmware/object/executable/ROM formats.
- **Key symbols/config:** multiple specific headers (`QL5`, `NqNq...`, `0xFB01`, etc.) plus metadata fields.
- **Dependencies/integration/risk:** Vintage formats; offset assumptions may be brittle on non-canonical dumps.

## `sources/base-system/file/magic/Magdir/sisu`
- **Purpose:** Detect SiSU markup variants via line regexes.
- **Key symbols/config:** `%? SiSU ...` patterns with version extraction.
- **Dependencies/integration/risk:** Pure textual heuristics; easy to maintain, moderate false-positive potential.

## `sources/base-system/file/magic/Magdir/sketch`
- **Purpose:** Detect Sketch document text.
- **Key symbols/config:** `##Sketch` search at start.
- **Dependencies/integration/risk:** Minimal and weak by design.

## `sources/base-system/file/magic/Magdir/smalltalk`
- **Purpose:** Detect GNU Smalltalk image files and endianness/version.
- **Key symbols/config:** `GSTIm\0\0`, endian bit in byte 7, version triplet.
- **Dependencies/integration/risk:** Simple and targeted.

## `sources/base-system/file/magic/Magdir/smile`
- **Purpose:** Detect Smile binary JSON format and decode header flags.
- **Key symbols/config:** `:)\n` + bitfield interpretation for version/compression/sharing options.
- **Dependencies/integration/risk:** Clear and robust for proper Smile headers.

## `sources/base-system/file/magic/Magdir/sniffer`
- **Purpose:** Comprehensive packet-capture detector (NetMon, pcap/pcapng, snoop-like vendor formats, etc.).
- **Key symbols/config:** many capture magics plus huge pcap linktype table, endian variants, specialized subparsers (`5view-le`, `novell-lanalyzer`).
- **Dependencies/integration/risk:** Very high complexity and ongoing registry churn risk; but strong operational value for network forensics workflows.

## `sources/base-system/file/magic/Magdir/softquad`
- **Purpose:** Detect SoftQuad Author/Editor/rules/font/troff artifacts.
- **Key symbols/config:** `<!SQ ...>` markers, PSI magics, troff-context markers; includes guard against 5View collision.
- **Dependencies/integration/risk:** Older ecosystem; partial overlap issues documented and mitigated.

## `sources/base-system/file/magic/Magdir/sosi`
- **Purpose:** Detect Norwegian SOSI map text format.
- **Key symbols/config:** searches for `.HODE`, `..OMR`, `..TRANSPAR`, `..SOSI-VERSJON`; MIME/ext set.
- **Dependencies/integration/risk:** End-marker `.SLUTT` is noted as unresolved in matcher, so detection may accept incomplete files.

## `sources/base-system/file/magic/Magdir/spec`
- **Purpose:** Detect SPEC benchmark raw result files (`SPECcpu`, `SPECjbb`, `SPECweb`).
- **Key symbols/config:** simple textual prefixes and version snippets.
- **Dependencies/integration/risk:** Narrow, low risk.

## `sources/base-system/file/magic/Magdir/spectrum`
- **Purpose:** Detect ZX Spectrum ecosystem formats (`TAP`, `TZX`, `RZX`, `SZX`, disk images, +3DOS headers).
- **Key symbols/config:** multiple signatures with subtype decoding and metadata (autostart line, block IDs, model IDs).
- **Dependencies/integration/risk:** Rich but heuristic guards are necessary; some entries intentionally skip known false-positive corpora.

## `sources/base-system/file/magic/Magdir/sql`
- **Purpose:** Broad DB/storage detector for MySQL/Maria, SQLite family (DB/WAL/SHM), plus H2, DuckDB, and others.
- **Key symbols/config:** many magic prefixes, deep SQLite header field decode, application-id/user-version mapping, WAL/SHM subparsers.
- **Dependencies/integration/risk:** Critical integration file; very high complexity and large heuristic surface, especially SQLite app-id attribution and extension overloading.

## `sources/base-system/file/magic/Magdir/ssh`
- **Purpose:** Detect OpenSSH/PuTTY key materials and KRL.
- **Key symbols/config:** PEM-like markers, OpenSSH public key prefixes (`ssh-rsa`, `ssh-ed25519`, FIDO variants), `SSHKRL` parser, `PuTTY-User-Key-File-`.
- **Dependencies/integration/risk:** Overlaps with generic PEM detection (`ssl`); ordering/strength affects final classification.

## `sources/base-system/file/magic/Magdir/ssl`
- **Purpose:** Detect SSL/TLS PEM cert/key formats and OpenSSL salted blobs.
- **Key symbols/config:** PEM begin lines for cert/request/RSA/DSA/EC keys, `Salted__`, base64 salted prefix.
- **Dependencies/integration/risk:** Shared namespace with `ssh` and `securitycerts`; classification precedence matters.

## `sources/base-system/file/magic/Magdir/statistics`
- **Purpose:** Detect Stata `.dta` (modern XML-like header form).
- **Key symbols/config:** `<stata_dta><header><release>` plus numeric release capture.
- **Dependencies/integration/risk:** Covers v13+ well; older binary Stata variants intentionally not handled.

## `sources/base-system/file/magic/Magdir/subtitle`
- **Purpose:** Detect subtitle formats (EBU-STL, SRT, WebVTT, TTML).
- **Key symbols/config:** format-specific regex/string headers, MIME/ext mappings, small metadata extraction.
- **Dependencies/integration/risk:** Regex-dependent; solid for canonical files, fragile for non-standard cue formatting.

## `sources/base-system/file/magic/Magdir/sun`
- **Purpose:** Detect legacy SunOS binaries/cores, snoop captures, SunPC/Cobalt artifacts.
- **Key symbols/config:** a.out-style masked magics, core layout checks, `snoop` type table.
- **Dependencies/integration/risk:** Legacy breadth with overlap concerns; comments indicate some disabled/conflicting rules.

## `sources/base-system/file/magic/Magdir/svf`
- **Purpose:** Detect SmartVersion `.svf` patch files.
- **Key symbols/config:** fixed `DFS File...difstream.com` header.
- **Dependencies/integration/risk:** Narrow and stable.

## `sources/base-system/file/magic/Magdir/syd`
- **Purpose:** Detect `syd` encrypted files and expose version-3 crypt header details.
- **Key symbols/config:** `\x7fSYD`, version byte, printed HMAC/IV hex and ciphertext length via `offset-53`.
- **Dependencies/integration/risk:** Newer entry; strong signature, but assumes fixed v3 layout for detailed decode.

## `sources/base-system/file/magic/Magdir/sylk`
- **Purpose:** Detect SYLK spreadsheet interchange documents.
- **Key symbols/config:** `ID;P` prefix + creator token extraction (Excel/Gnumeric/etc.), MIME/ext.
- **Dependencies/integration/risk:** Includes anti-short-file guard; still text-heuristic prone.

## `sources/base-system/file/magic/Magdir/symbos`
- **Purpose:** Detect SymbOS executable/driver/video/document and related ST2 music marker.
- **Key symbols/config:** signatures at fixed offsets (`SymExe`, `SMD1`, `SymVid`, `INFOq\0`).
- **Dependencies/integration/risk:** Niche ecosystem; stable signature-based.

## `sources/base-system/file/magic/Magdir/sysex`
- **Purpose:** Detect MIDI SysEx files and map manufacturer IDs/selected device commands.
- **Key symbols/config:** start/7-bit mask check, `midi-sysex` named parser, very large manufacturer table, EOX position checks.
- **Dependencies/integration/risk:** Extensive vendor table may age; heuristic guard added to avoid FAT/other false positives.

## `sources/base-system/file/magic/Magdir/tapebackup`
- **Purpose:** Detect assorted tape-backup formats (QIC-80, Colorado, NovaStor, ArcServe, AS/400 SAVLIB, etc.).
- **Key symbols/config:** several independent fixed signatures and label extraction offsets.
- **Dependencies/integration/risk:** Multi-format legacy set; mostly deterministic but sparse validation.

## `sources/base-system/file/magic/Magdir/tcl`
- **Purpose:** Detect Tcl/Tk scripts.
- **Key symbols/config:** shebang variants and `package req` regex checks.
- **Dependencies/integration/risk:** Text heuristic with reasonable specificity.

## `sources/base-system/file/magic/Magdir/teapot`
- **Purpose:** Detect teapot worksheet (XDR) files.
- **Key symbols/config:** `#!teapot\nxdr`.
- **Dependencies/integration/risk:** Single-signature rule.

## `sources/base-system/file/magic/Magdir/terminfo`
- **Purpose:** Detect compiled terminfo entries and curses screen dumps (SVr*, ncurses6, PDCurses, Solaris xcurses).
- **Key symbols/config:** legacy/new magic bytes (`\032\001`, `\036\002`), name-list regex, multiple screen-image signatures.
- **Dependencies/integration/risk:** Known conflicts (e.g., Targa/C64) addressed via guards; still collision-prone due short historical magics.

## `sources/base-system/file/magic/Magdir/tex`
- **Purpose:** Detect TeX ecosystem: DVI/fonts/transcripts/LaTeX/BibTeX/ConTeXt/LyX.
- **Key symbols/config:** binary DVI/font magics plus many text command searches with strength tuning.
- **Dependencies/integration/risk:** Broad heuristic text coverage may overlap with other plaintext formats; strong practical utility.

## `sources/base-system/file/magic/Magdir/tgif`
- **Purpose:** Detect `tgif` files and version.
- **Key symbols/config:** `%TGIF ` plus version string.
- **Dependencies/integration/risk:** Minimal.

## `sources/base-system/file/magic/Magdir/ti-8x`
- **Purpose:** Detect many TI calculator file families (TI-73/8x/9x, flash upgrades, skins, TI-99 image marker).
- **Key symbols/config:** model prefix strings (`**TI83**`, etc.) with type-byte maps at fixed offsets.
- **Dependencies/integration/risk:** Large static enum tables; good legacy coverage, possible incompleteness explicitly noted.

## `sources/base-system/file/magic/Magdir/timezone`
- **Purpose:** Detect tzfile timezone data (`TZif`) and older formats with summary counts.
- **Key symbols/config:** `timezone` named parser for version/flag counts; slim/fat distinction.
- **Dependencies/integration/risk:** Stable core format; old-format fallbacks are broad.

## `sources/base-system/file/magic/Magdir/tplink`
- **Purpose:** Detect TP-Link/OpenWrt firmware and decode header/kernel/rootfs metadata.
- **Key symbols/config:** guarded header-version checks, `firmware-tplink` named parser, offsets for hardware ID, region, chunk locations, `indirect` to nested payload magic.
- **Dependencies/integration/risk:** Heuristic defenses against Windows cache/Norton false positives; offset-dependent parsing can break on header revisions.

## `sources/base-system/file/magic/Magdir/troff`
- **Purpose:** Detect troff/preprocessor source and ditroff output.
- **Key symbols/config:** line-start macro/comment patterns, device tags (`ps`, `dvi`, `X75`, etc.), old binary markers.
- **Dependencies/integration/risk:** Text heuristics, reasonably conservative with strength boosts.

## `sources/base-system/file/magic/Magdir/tuxedo`
- **Purpose:** Detect BEA TUXEDO DES mask data.
- **Key symbols/config:** fixed 16-byte sequence.
- **Dependencies/integration/risk:** Single-pattern legacy rule.

## `sources/base-system/file/magic/Magdir/typeset`
- **Purpose:** Detect Xerox InterPress data.
- **Key symbols/config:** `Interpress/Xerox` plus optional version string.
- **Dependencies/integration/risk:** Minimal.

## `sources/base-system/file/magic/Magdir/uf2`
- **Purpose:** Detect UF2 firmware images and decode flags/family IDs/base address/block count.
- **Key symbols/config:** `UF2\n`, option bitmasks, large generated family-id mapping block.
- **Dependencies/integration/risk:** Family table needs periodic sync with upstream JSON; otherwise robust.

## `sources/base-system/file/magic/Magdir/unicode`
- **Purpose:** Detect select Unicode/BOM-prefixed encodings not fully covered elsewhere.
- **Key symbols/config:** UTF-7 variants, UTF-32 BOMs, UTF-8-EBCDIC, SCSU marker.
- **Dependencies/integration/risk:** Complements `file_ascmagic`; intentionally partial coverage.

## `sources/base-system/file/magic/Magdir/unisig`
- **Purpose:** Detect Unisig uniform-signature wrapper.
- **Key symbols/config:** fixed 7-byte preamble, type byte dispatch to UUID or URI payload parsing.
- **Dependencies/integration/risk:** Format-specific and low ambiguity.

## `sources/base-system/file/magic/Magdir/unknown`
- **Purpose:** Catch a few “unknown machine” executable magics.
- **Key symbols/config:** only `0x10c` and `0x10e` active; many ambiguous entries intentionally commented out.
- **Dependencies/integration/risk:** Defensive design to avoid clashes with known platforms.

## `sources/base-system/file/magic/Magdir/usd`
- **Purpose:** Detect Pixar USD binary crate and USDA ASCII.
- **Key symbols/config:** `PXR-USDC` with version triplet, `#usda ` header.
- **Dependencies/integration/risk:** Stable and clear signatures.

## `sources/base-system/file/magic/Magdir/uterus`
- **Purpose:** Detect uterus file format with endian/compression/version hints.
- **Key symbols/config:** `UTE+vX.Y`, endian marker (`<>`/`><`), field `slut size`, compression bit.
- **Dependencies/integration/risk:** Niche format; unusual field names preserved from format.

## `sources/base-system/file/magic/Magdir/uuencode`
- **Purpose:** Detect uuencoded/xxencoded and related text-armored batch formats (btoa/ship/bencode).
- **Key symbols/config:** `begin <mode> <name>` regex + line-shape checks for uu/xx payload.
- **Dependencies/integration/risk:** Regex-based; good utility but susceptible to crafted text collisions.

## `sources/base-system/file/magic/Magdir/uxn`
- **Purpose:** Detect Uxn/Varvara ROM images with metadata pointer.
- **Key symbols/config:** opcode-pattern sequence at fixed offsets and metadata string dereference.
- **Dependencies/integration/risk:** Very specific signature, low false-positive risk.

## Study Notes (cross-cutting)
- This group is dominated by **legacy/long-tail format detection** using `file(1)` magic DSL primitives: `string`, numeric endianness ops, `search/regex`, `name`/`use`, and `indirect`.
- High-risk files for regressions are the **large multiplexers**: `riff`, `sql`, `python`, `sniffer`, `printer`, `pgp`; they combine deep branching + heuristic exclusions.
- The repository style favors **pragmatic false-positive guards** (comments with real conflicting samples). Future edits should preserve ordering/strength and add conflict fixtures when adding signatures.

