# Research: sources/base-system/file/magic/Magdir/lauterbach

Source group: `group-002059-1b11db22521a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/magic/Magdir/images`
- **Purpose:** Central `file(1)` magic database for many raster/vector/scientific/game image formats (and some adjacent media/container signatures).
- **Important symbols/config:** Heavy use of named subrules (`name`/`use`) like `tga-image`, `netpbm`, `tiff_ifd`, `jpeg_segment`, `degas-bitmap`; extensive `!:mime`, `!:ext`, `!:strength`; many conflict guards (`search`, bounds checks, bitmasks, dimensional sanity checks).
- **Dependencies:** Internal recursion/subrules plus cross-Magdir calls (notably `use jpeg` for embedded JPEG cases, and other shared named rules referenced via `use`/`indirect`).
- **Integration role:** One of the highest-impact Magdir files; ordering/strength tuning here strongly affects global type resolution quality.
- **Risks:** High false-positive surface due to broad format coverage and weak historical signatures (`BM`, `BA`, `CI`, etc.); performance risk from large `search` windows; maintenance risk from duplicated/near-duplicated logic.
- **Study notes:** Focus first on conflict-management patterns (guard bytes + strength + range constraints), then named-rule graph (`name/use`) to understand recursion and reusable parsers.

## FILE: `sources/base-system/file/magic/Magdir/inform`
- **Purpose:** Detect Inform interactive fiction source text.
- **Important symbols/config:** Single `search/100/cW` for `constant story`.
- **Dependencies:** None beyond core magic operators.
- **Integration role:** Lightweight text classifier.
- **Risks:** Very narrow heuristic; easy miss for valid Inform files without that phrase.
- **Study notes:** Candidate for additional modern Inform 6/7 markers if recall needs improvement.

## FILE: `sources/base-system/file/magic/Magdir/intel`
- **Purpose:** Detect x86/Intel-related binaries: legacy COFF executables/objects, BIOS option ROMs, SPI flash descriptors, ACPI AML tables, SMBIOS markers.
- **Important symbols/config:** COFF machine IDs (`0514`, `0x0200`, `0x8664`) routed to `display-coff`; ROM parsing with `0x55AA`, PnP `$PnP`, PCI `PCIR`; ACPI table dispatch via signatures (`DSDT`, `FACP`, etc.).
- **Dependencies:** Uses named rules from elsewhere (`display-coff`, `PCI-vendor`, `PCI-class`), plus endian-inverted calls (`\^`).
- **Integration role:** Bridges executable/object identification with firmware/ROM metadata extraction.
- **Risks:** Collision-prone top signatures (`0x55AA`, legacy COFF values); relies on layered guards to suppress misfires.
- **Study notes:** Validate external rule availability (`display-coff`/PCI decoders) when auditing portability.

## FILE: `sources/base-system/file/magic/Magdir/interleaf`
- **Purpose:** Detect Interleaf TPS saved/document text files.
- **Important symbols/config:** Two top-level signatures (`\210OPS`, `<!OPS`) plus version extraction.
- **Dependencies:** None.
- **Integration role:** Legacy DTP/document format support.
- **Risks:** Minimal; straightforward fixed-string matching.
- **Study notes:** Very stable legacy rule set.

## FILE: `sources/base-system/file/magic/Magdir/island`
- **Purpose:** Detect IslandWrite/IslandDraw documents.
- **Important symbols/config:** Offset-based string checks (`pgscriptver` at 4, `DrawFile` at 13).
- **Dependencies:** None.
- **Integration role:** Narrow legacy desktop publishing format detection.
- **Risks:** Offset assumptions are rigid.
- **Study notes:** Good example of old SunOS-era literal-offset signatures.

## FILE: `sources/base-system/file/magic/Magdir/ispell`
- **Purpose:** Detect ispell/MySpell/Hunspell/aspell binaries and affix/personal dictionary text formats.
- **Important symbols/config:** Endian-aware ispell hash magic (`0x9600..0x9603`), `ISPL` v4 hash blocks, large heuristic `spell-aff` rule using `SET`, `LANG`, `FLAG`, `SFX`, `defstringtype`; aspell `rws/pws/prepl` support.
- **Dependencies:** Internal named rule `spell-aff`; no major external calls.
- **Integration role:** Linguistic dictionary/config file classification with rich metadata extraction.
- **Risks:** Heuristic text matching can overmatch scripts/configs; very large search windows increase cost; many branch conditions increase maintenance complexity.
- **Study notes:** Map the detection flow by entrypoint (`#`, BOM, `SET`, `FLAG`, `LANG`) to reason about false positives.

## FILE: `sources/base-system/file/magic/Magdir/isz`
- **Purpose:** Detect ISO Zipped (`.isz`) container.
- **Important symbols/config:** `IsZ!` magic plus header size/version/serial/password flag extraction.
- **Dependencies:** None.
- **Integration role:** Optical-media archive subtype identification.
- **Risks:** Limited deep validation (sector/block fields commented out).
- **Study notes:** Good candidate for stronger structural checks if needed.

## FILE: `sources/base-system/file/magic/Magdir/java`
- **Purpose:** Detect Java-related artifacts: serialization streams, keystores, source hints, HPROF dumps, jmod, jimage, manifest/signature text.
- **Important symbols/config:** `0xaced`, `0xfeedfeed`, `0xcececece`, `0xcafedada` (both endians), `JM` jmod, textual manifest markers.
- **Dependencies:** None.
- **Integration role:** Complements JVM ecosystem detection beyond `.class`/`cafebabe` logic handled elsewhere.
- **Risks:** Regex-based source detection is weak and may collide with generic text.
- **Study notes:** Distinguish binary-strong vs text-heuristic entries when triaging misclassification reports.

## FILE: `sources/base-system/file/magic/Magdir/javascript`
- **Purpose:** Detect Node.js scripts, JavaScript source patterns, React Native bundles, Hermes bytecode, and V8 bytecode variants.
- **Important symbols/config:** Shebang variants, multiple regex/search signatures (`use strict`, imports/exports, `require`), Hermes fixed LE quad, deep V8 structural parsing keyed by `0xC0DE` markers/checksums.
- **Dependencies:** None external.
- **Integration role:** Text + bytecode coverage for JS tooling/runtime artifacts.
- **Risks:** Source regexes can overmatch other languages; V8 version hash table can age quickly as engines evolve.
- **Study notes:** V8 section is highly version-fragile; maintenance requires periodic hash updates.

## FILE: `sources/base-system/file/magic/Magdir/jpeg`
- **Purpose:** Detect JPEG family: baseline JPEG/JFIF/Exif, JPEG-LS, JPEG 2000 variants, JPEG XR, JPEG XL.
- **Important symbols/config:** Top-level SOI matching with strength boost; recursive `jpeg_segment` parser; JP2 brand disambiguation; JXR structural checks and `jxr-info` metadata decode; JXL codestream/container signatures.
- **Dependencies:** Internal named rules (`jpeg`, `jpeg_segment`, `jxr-info`); reused by other Magdirs via `use jpeg`.
- **Integration role:** Core image detector reused by embedded-format rules (e.g., other containers).
- **Risks:** Segment recursion/heuristics can misparse malformed streams; many adjacent JPEG-family signatures require careful precedence.
- **Study notes:** Understand the recursive segment walk and where it intentionally skips full validation.

## FILE: `sources/base-system/file/magic/Magdir/k9`
- **Purpose:** Detect K9 Self-Validating Components (`K9!`) and optional security-level markers.
- **Important symbols/config:** Base magic + MIME/ext; follow-up `search/1024` for `security_level: 'Kennel|Yard|Hunt`; contract marker `K9Pedigree`.
- **Dependencies:** None.
- **Integration role:** New/custom format integration with tier metadata.
- **Risks:** Multiple top-level matches can produce overlapping descriptions; broad text searches may trigger in unrelated payloads containing those strings.
- **Study notes:** Confirm intended precedence/output behavior for base vs level-specific matches.

## FILE: `sources/base-system/file/magic/Magdir/karma`
- **Purpose:** Detect Karma data structure files.
- **Important symbols/config:** `KarmaRHD Version` magic + version integer.
- **Dependencies:** None.
- **Integration role:** Niche scientific data format detection.
- **Risks:** Minimal; narrow signature.
- **Study notes:** Straightforward legacy rule.

## FILE: `sources/base-system/file/magic/Magdir/kde`
- **Purpose:** Detect KDE desktop/config and xmcd database text files.
- **Important symbols/config:** Line-start textual markers (`[KDE Desktop Entry]`, `# KDE Config File`, `# xmcd`).
- **Dependencies:** None.
- **Integration role:** Desktop metadata/config classification.
- **Risks:** Text signature overlap with comments/templates is possible.
- **Study notes:** MIME choice (`application/x-kdelnk`) reflects legacy conventions.

## FILE: `sources/base-system/file/magic/Magdir/keepass`
- **Purpose:** Detect KeePass databases (KDB/KDBX).
- **Important symbols/config:** Primary magic `0x9AA2D903`; subtype by secondary word (`...FB65` KDB 1.x, `...FB67` KDBX 2.x) with cipher/group/entry/round metadata.
- **Dependencies:** None.
- **Integration role:** Security-sensitive credential store identification.
- **Risks:** Limited parsing depth for KDBX 2.x branch (mostly version tag only).
- **Study notes:** Useful for inventorying encrypted credential artifacts in scans.

## FILE: `sources/base-system/file/magic/Magdir/kerberos`
- **Purpose:** Detect Kerberos keytab binary files and print selected principal metadata.
- **Important symbols/config:** Top magic `0x05020000`; named parser `keytab_entry` uses chained `pstring/H` and timestamps/type fields.
- **Dependencies:** Internal `name/use` only.
- **Integration role:** Auth/key material format detection.
- **Risks:** Parser is explicitly partial (comments describe missing iteration/optional-field mechanisms), so multi-entry decoding is incomplete.
- **Study notes:** Treat as demonstrative parsing scaffold, not full keytab validator.

## FILE: `sources/base-system/file/magic/Magdir/keyman`
- **Purpose:** Detect Keyman compiled keyboard files (`.kmx`).
- **Important symbols/config:** `KXTS` magic, version at offset 4, `KMX+ Data` flag bit check.
- **Dependencies:** None.
- **Integration role:** Input-method binary identification.
- **Risks:** Single-format focus; `.kmp` handled elsewhere (archive).
- **Study notes:** Small, modern, low-maintenance rule.

## FILE: `sources/base-system/file/magic/Magdir/kicad`
- **Purpose:** Detect KiCad project artifacts (schematics, symbols, boards, footprints, netlists, library tables; modern + legacy).
- **Important symbols/config:** Textual S-expression and legacy headers (`(kicad_sch`, `EESchema`, `(kicad_pcb`, etc.) with version extraction.
- **Dependencies:** None.
- **Integration role:** CAD/ecad text format classification by subtype.
- **Risks:** Prefix-based text matching can collide with snippets; mostly mitigated by exact leading tokens.
- **Study notes:** Good coverage for both old and new KiCad ecosystems.

## FILE: `sources/base-system/file/magic/Magdir/kml`
- **Purpose:** Detect KML/KMZ geospatial documents (Google and OpenGIS namespaces).
- **Important symbols/config:** XML preamble + namespace search/version extraction; KMZ via ZIP local header + `doc.kml`.
- **Dependencies:** None.
- **Integration role:** Geospatial document typing including compressed package form.
- **Risks:** Namespace search window assumptions may miss unusual formatting.
- **Study notes:** Distinguishes `earth.google.com` vs `opengis.net/kml`.

## FILE: `sources/base-system/file/magic/Magdir/lammps`
- **Purpose:** Detect LAMMPS simulation artifacts (restart, binary/text dumps, logs, data files).
- **Important symbols/config:** Endian-specific binary sentinels (`-8`, `-10`, `LammpS RestartT`, `DUMPATOM`, `DUMPCUSTOM`) and text headers.
- **Dependencies:** None.
- **Integration role:** Scientific workflow file identification with endian/time-step hints.
- **Risks:** Some signatures are short/common in text context; binary entries are stronger.
- **Study notes:** Clear split between binary structured formats and human-readable logs/data.

## FILE: `sources/base-system/file/magic/Magdir/lauterbach`
- **Purpose:** Detect Lauterbach Trace32 analyzer data files.
- **Important symbols/config:** Single literal `trace32 analyzer data`; ext `ad`.
- **Dependencies:** None.
- **Integration role:** Embedded/debug trace artifact recognition.
- **Risks:** Minimal.
- **Study notes:** Very narrow signature rule.

## FILE: `sources/base-system/file/magic/Magdir/lecter`
- **Purpose:** Detect DEC SRC Virtual Paper Lectern files.
- **Important symbols/config:** Simple `lect` magic.
- **Dependencies:** None.
- **Integration role:** Legacy document format support.
- **Risks:** Extremely short signature; potential accidental collisions.
- **Study notes:** Candidate for stronger secondary checks.

## FILE: `sources/base-system/file/magic/Magdir/lex`
- **Purpose:** Detect lex/flex-generated C and lex specification files.
- **Important symbols/config:** Searches for `yyprevious`, `generated by flex`, and `%{`.
- **Dependencies:** None.
- **Integration role:** Source/build-artifact classification in C toolchains.
- **Risks:** `%{` is broad; ordering with other language detectors matters.
- **Study notes:** Heuristic quality depends on nearby rules and match strength.

## FILE: `sources/base-system/file/magic/Magdir/lif`
- **Purpose:** Detect HP LIF disk images and extract volume/directory metadata.
- **Important symbols/config:** Base `0x8000` with anti-collision guards; routed to `lif-file`; prints label, version, directory offsets/lengths, extension fields.
- **Dependencies:** Internal `lif-file` named rule.
- **Integration role:** Distinguishes LIF images from colliding Atari DEGAS compressed bitmap signatures.
- **Risks:** High collision potential due shared leading word; mitigated by multi-field sanity checks.
- **Study notes:** Good case study in adding defensive predicates around historically ambiguous magics.

