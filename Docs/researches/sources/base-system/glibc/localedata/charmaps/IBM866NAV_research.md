# Research: sources/base-system/glibc/localedata/charmaps/IBM866NAV

Source group: `group-002377-9e3bb631c48e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### IBM857
- **Purpose:** DOS Turkish-compatible single-byte charmap (`CP857`/`857`) for Unicode conversion.
- **Important symbols/config:** ASCII in `0x00–0x7F`; Turkish-specific letters (`U+0131`, `U+0130`, `U+015E`, `U+015F`, `U+011E`, `U+011F`) in upper half.
- **Dependencies:** Consumed by glibc `localedef`/`iconv` charmap pipeline under `localedata/charmaps`.
- **Integration role:** Enables legacy CP857 text round-trip and locale input/output conversion.
- **Risks/study notes:** Similar visual glyphs (`I/İ/ı`) are easy to corrupt in wrong charset assumptions.

### IBM858
- **Purpose:** CP858 (DOS Latin-1 style with euro).
- **Important symbols/config:** Comment explicitly says CP850-equivalent except `0xD5 -> U+20AC`; aliases `CP858`, `858`.
- **Dependencies:** Same glibc charmap consumers; upstream note references IBM CP file plus Unicode.
- **Integration role:** Backward-compatible CP850 workflows needing euro support.
- **Risks/study notes:** Control range `0x01–0x1F` intentionally forced ASCII-compatible, diverging from IBM source table.

### IBM860
- **Purpose:** DOS Portuguese code page (`CP860`/`860`).
- **Important symbols/config:** Portuguese diacritics plus box-drawing and math/Greek symbols in high bytes.
- **Dependencies:** Used by glibc locale build and iconv conversion tables.
- **Integration role:** Legacy Portuguese DOS text interoperability.
- **Risks/study notes:** Contains mixed language/math glyph block; mis-decoding often looks “partially readable,” masking charset bugs.

### IBM861
- **Purpose:** Icelandic DOS code page (`CP861`, `CP-IS`).
- **Important symbols/config:** Includes Icelandic letters (`Ð/ð/Þ/þ`) and Nordic symbols; DOS graphics region retained.
- **Dependencies:** Standard charmap ingestion by `localedef`/iconv.
- **Integration role:** Converts historic Icelandic DOS content.
- **Risks/study notes:** Close to other DOS pages (865/860), but key Icelandic byte assignments differ.

### IBM862
- **Purpose:** Hebrew DOS code page (`CP862`/`862`).
- **Important symbols/config:** Hebrew alphabet occupies `0x80–0x9A`; ASCII and DOS box-drawing/math remain elsewhere.
- **Dependencies:** glibc charmap parser and conversion generation.
- **Integration role:** Legacy Hebrew text decoding/encoding for DOS-origin files.
- **Risks/study notes:** No bidi shaping logic here; this is raw byte↔code point mapping only.

### IBM863
- **Purpose:** Canadian French DOS code page (`CP863`/`863`).
- **Important symbols/config:** French accented letters and punctuation variants in upper half; source cites IBM keyboard/code page doc.
- **Dependencies:** Same localedata toolchain.
- **Integration role:** Interop for Quebec/Canadian French DOS archives.
- **Risks/study notes:** Some slots differ subtly from CP850; “mostly works” conversions can still corrupt diacritics.

### IBM864
- **Purpose:** Arabic DOS code page (`CP864`), auto-generated from charDB.
- **Important symbols/config:** Extensive Arabic presentation forms/ligatures (`U+FE..`) and Arabic-Indic digits; Arabic percent/comma/question marks.
- **Dependencies:** charDB-derived mapping consumed by glibc conversion builders.
- **Integration role:** Supports DOS Arabic documents using contextual presentation-form code points.
- **Risks/study notes:** Contains shaping forms, not just base letters; also has sparse/irregular byte coverage compared with Western pages.

### IBM865
- **Purpose:** Nordic DOS code page (`CP865`/`865`).
- **Important symbols/config:** Scandinavian letters plus box-drawing/math block; based on DOS 3.3 reference.
- **Dependencies:** Standard glibc charmap usage.
- **Integration role:** Legacy Nordic DOS data conversion.
- **Risks/study notes:** Often confused with CP437/CP850; a few high-byte differences matter for round-trip fidelity.

### IBM866
- **Purpose:** Cyrillic DOS code page (`CP866`/`866`), auto-generated.
- **Important symbols/config:** Russian/Ukrainian Cyrillic letters in contiguous ranges; DOS box drawing preserved.
- **Dependencies:** charDB -> glibc localedata/iconv tables.
- **Integration role:** Core legacy Cyrillic DOS compatibility path.
- **Risks/study notes:** Multiple “866-like” variants exist; exact table choice is critical for Ukrainian letters.

### IBM866NAV
- **Purpose:** Ukrainian variant derived from IBM866 for `keyrus`/DOS workflows.
- **Important symbols/config:** Commented provenance; modifies upper Cyrillic region (notably `0xF2–0xFB`) for Ukrainian usage.
- **Dependencies:** Same glibc charmap machinery; conceptually depends on IBM866 baseline.
- **Integration role:** Accurate decoding of Ukrainian DOS texts produced with specific driver conventions.
- **Risks/study notes:** Not interchangeable with plain CP866; wrong choice produces systematic but subtle letter substitutions.

### IBM868
- **Purpose:** Arabic DOS page (`CP868`, `CP-AR`).
- **Important symbols/config:** Base Arabic letters mixed with many initial/medial/final presentation forms and a compatibility private-use code (`U+E016`).
- **Dependencies:** glibc charmap parser + iconv generation.
- **Integration role:** Legacy Arabic data conversion in IBM/DOS ecosystems.
- **Risks/study notes:** Presence of PUA and contextual forms increases normalization and search/index mismatch risk.

### IBM869
- **Purpose:** Greek DOS code page (`CP869`, `CP-GR`).
- **Important symbols/config:** Dense Greek alphabet with tonos/dialytika plus DOS graphics; high-byte region is intentionally non-contiguous.
- **Dependencies:** localedef/iconv charmap consumption.
- **Integration role:** Greek DOS text interop.
- **Risks/study notes:** Sparse assignments in `0x80–0x9F` make fallback assumptions unsafe.

### IBM870
- **Purpose:** EBCDIC for Romanian/Eastern Europe (`CP870`, `EBCDIC-CP-ROECE`, `EBCDIC-CP-YU`).
- **Important symbols/config:** Full EBCDIC control set semantics; Latin letters and punctuation are non-ASCII-ordered.
- **Dependencies:** EBCDIC-aware conversion path in glibc iconv/localedata.
- **Integration role:** Mainframe/terminal data interchange for CP870 environments.
- **Risks/study notes:** Treating as ASCII-compatible is catastrophic; control-byte meanings differ from C0 ASCII expectations.

### IBM871
- **Purpose:** Icelandic EBCDIC (`CP871`, `EBCDIC-CP-IS`).
- **Important symbols/config:** EBCDIC controls plus Icelandic/Nordic letters (`Þ/þ`, `Ð/ð`, `Æ/æ`, `Ø/ø` etc.).
- **Dependencies:** Same EBCDIC conversion infrastructure.
- **Integration role:** Legacy IBM host interoperability for Icelandic data.
- **Risks/study notes:** Byte ordering and alphabet placement differ sharply from ISO-8859/CP861 families.

### IBM874
- **Purpose:** Thai single-byte code page (`CP874`, alias `WINDOWS-874`), auto-generated.
- **Important symbols/config:** Thai block `0xA1–0xFB`, plus punctuation/euro in C1 area.
- **Dependencies:** charDB-derived mapping in glibc localedata.
- **Integration role:** Thai legacy text conversion in Windows/IBM-874 compatible streams.
- **Risks/study notes:** Combining marks are encoded as separate bytes; rendering correctness depends on higher-level text engines.

### IBM875
- **Purpose:** Greek EBCDIC (`CP875`, `EBCDIC-GREEK`).
- **Important symbols/config:** EBCDIC control architecture with Greek capitals/smalls and tonos variants.
- **Dependencies:** EBCDIC iconv/localedef support.
- **Integration role:** Greek host-system interop for IBM platforms.
- **Risks/study notes:** Mixed Latin helper characters are present; assuming pure Greek domain can mislead validation logic.

### IBM880
- **Purpose:** Cyrillic EBCDIC (`CP880`, `EBCDIC-CYRILLIC`).
- **Important symbols/config:** EBCDIC controls plus Cyrillic letters (including Serbo-Croatian-specific letters) and Latin scaffolding.
- **Dependencies:** glibc EBCDIC conversion pipeline.
- **Integration role:** Mainframe-style Cyrillic exchange.
- **Risks/study notes:** Similar to other EBCDIC Cyrillic sets but not identical; alias correctness matters for archival data.

### IBM891
- **Purpose:** Minimal CP891 mapping.
- **Important symbols/config:** Only ASCII/control range `0x00–0x7F` is defined; no extended-byte mappings.
- **Dependencies:** Same parser/toolchain, but with sparse table.
- **Integration role:** Likely compatibility placeholder for constrained legacy context.
- **Risks/study notes:** Bytes `0x80–0xFF` undefined; encoding arbitrary 8-bit data will fail or be lossy.

### IBM903
- **Purpose:** Minimal CP903 mapping.
- **Important symbols/config:** Like IBM891, defines only `0x00–0x7F`.
- **Dependencies:** Standard glibc localedata handling for partial charmaps.
- **Integration role:** Provides explicit mapping for a limited legacy charset footprint.
- **Risks/study notes:** Extended-byte inputs are unsupported; downstream behavior depends on strict/error vs replacement policy.

### IBM904
- **Purpose:** CP904 with near-ASCII behavior and tiny extension.
- **Important symbols/config:** Mostly ASCII; explicit extras include `0x80 -> U+00A2`, `0xFD -> U+00AC`, `0xFE -> U+00A6`.
- **Dependencies:** Same charmap loading path.
- **Integration role:** Niche compatibility mapping where only a few non-ASCII symbols are needed.
- **Risks/study notes:** Highly sparse upper range; many high bytes unmapped.

### IBM905
- **Purpose:** Turkish EBCDIC (`CP905`, `EBCDIC-CP-TR`).
- **Important symbols/config:** EBCDIC control structure with Turkish letters (`İ/ı`, `Ş/ş`, `Ğ/ğ`, `Ç/ç`) plus additional Latin-extended symbols.
- **Dependencies:** EBCDIC conversion support in glibc.
- **Integration role:** IBM host interoperability for Turkish text.
- **Risks/study notes:** Contains both Turkish and extra extended Latin letters; sanitizers that expect a tight language set may reject valid bytes.

### IBM918
- **Purpose:** Arabic EBCDIC (`CP918`, `EBCDIC-CP-AR2`).
- **Important symbols/config:** EBCDIC controls with Arabic letters, Arabic-Indic digits, and presentation forms (`FE..` range).
- **Dependencies:** EBCDIC + Arabic mapping support in iconv generation.
- **Integration role:** Mainframe Arabic data interchange.
- **Risks/study notes:** Contextual glyph forms embedded in encoding raise normalization and modern-Unicode interoperability concerns.

### IBM922
- **Purpose:** CP922 single-byte Latin-extended mapping.
- **Important symbols/config:** ASCII + C1 controls + `0xA0–0xFF` Latin-1/Latin-2-like repertoire including `Š/š`, `Ž/ž`.
- **Dependencies:** glibc localedata parser; straightforward 8-bit mapping generation.
- **Integration role:** Legacy Central/South European text conversion where CP922 is expected.
- **Risks/study notes:** Control slots are explicitly marked `<control>`; text pipelines must avoid interpreting C1 bytes as printable characters.

