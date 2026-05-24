# Research: sources/base-system/glibc/localedata/charmaps/CSA_Z243.4-1985-GR

Source group: `group-002373-3dad109c06c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `CP774`
- **Purpose:** DOS-era Baltic/Latin+graphics 8-bit charmap for glibc locale/iconv use.
- **Important symbols/config:** `<code_set_name> CP774`; full 0x00–0xFF map; includes Baltic letters (ogonek/caron/macron set), box-drawing, Greek/math symbols; `WIDTH` declares all printable bytes width `1`.
- **Dependencies/integration role:** Consumed by `localedef`/charmap parser; used by locales that select CP774 for byte↔Unicode conversion and collation input normalization.
- **Risks/study notes:** Legacy superset behavior can cause mojibake if confused with CP775/CP437; includes symbols with ambiguous semantics (e.g., Greek/math reused in DOS UIs).

### `CP775`
- **Purpose:** IBM/Microsoft Baltic DOS code page mapping (explicitly sourced from Microsoft CP775 table).
- **Important symbols/config:** `<code_set_name> CP775`; aliases/comments indicate vendor source; rich Baltic letters (Latvian/Lithuanian), box-drawing, punctuation quotes; `WIDTH` marks 0x20–0xFF as width `1`.
- **Dependencies/integration role:** Primary legacy Baltic PC encoding in glibc conversion pipeline.
- **Risks/study notes:** Close to CP774 but not identical; byte-level swaps around national letters/quotes are high-risk for round-trip data exchange.

### `CSA_Z243.4-1985-1`
- **Purpose:** Canadian ISO646 7-bit variant (French-oriented substitutions).
- **Important symbols/config:** Aliases `ISO-IR-121`, `ISO646-CA`, `CSA7-1`, `CA`; replaces several ASCII punctuation slots with accented letters (e.g., `0x40`, `0x5B-0x5E`, `0x60`, `0x7B-0x7E`).
- **Dependencies/integration role:** Used where historical Canadian terminal/text standards are required.
- **Risks/study notes:** Not ASCII-compatible in substituted positions; source code/scripts can break if interpreted under this set.

### `CSA_Z243.4-1985-2`
- **Purpose:** Second Canadian ISO646 7-bit variant (`ISO646-CA2`).
- **Important symbols/config:** Similar to `-1` but key difference at `0x5E` (`É` uppercase here vs `î` in `-1`); aliases `ISO-IR-122`, `CSA7-2`.
- **Dependencies/integration role:** Alternative legacy CA profile for locale/charmap selection.
- **Risks/study notes:** Extremely similar sibling; single-byte differences can silently corrupt mixed archives.

### `CSA_Z243.4-1985-GR`
- **Purpose:** Canadian 8-bit “GR” extension including C1 controls + Latin-1-like right half + line-drawing.
- **Important symbols/config:** Alias `ISO-IR-123`; 0x80–0x9F explicitly mapped to C1 controls; 0xA0–0xFF includes superscripts, fractions, arrows, French accents, and box-drawing.
- **Dependencies/integration role:** Supports extended terminal/document interchange beyond 7-bit CSA variants.
- **Risks/study notes:** Control-byte meanings in 0x80–0x9F can conflict with systems treating them as printable bytes.

### `CSN_369103`
- **Purpose:** ECMA-registered Czechoslovak/Central-European 8-bit set (`ISO-IR-139`).
- **Important symbols/config:** ASCII/C1 base plus dense Central European diacritics (ogonek/caron/double-acute, etc.) across 0xA0–0xFF.
- **Dependencies/integration role:** Historical Czech/Slovak text interoperability in glibc conversion tables.
- **Risks/study notes:** Many visually similar diacritics and combining-related symbols; easy to mis-map against ISO-8859-2/CP852 families.

### `CWI`
- **Purpose:** Hungarian PC code page variant (`CWI-2` / `CP-HU`).
- **Important symbols/config:** CP437-like base with Hungarian letters (`Ő/ő`, `Ű/ű`), extensive box-drawing, Greek/math block; includes private-use `<UE01F>` for “Hungarian Florinth”.
- **Dependencies/integration role:** Legacy Hungarian DOS ecosystem compatibility.
- **Risks/study notes:** Private-use code point is non-portable; currency symbol handling is a migration hotspot.

### `DEC-MCS`
- **Purpose:** DEC Multinational Character Set (VAX/VMS era), alias `DEC`.
- **Important symbols/config:** ASCII/C1 plus Latin supplement subset in upper bytes, including ligatures `Œ/œ`, `Ÿ`, and Western European diacritics.
- **Dependencies/integration role:** Required for DEC terminal/file interoperability and historical data import.
- **Risks/study notes:** Similar but not identical to ISO-8859-1; conversion assumptions based on Latin-1 can be wrong.

### `DIN_66003`
- **Purpose:** German ISO646 national variant (`ISO646-DE`, alias `DE`).
- **Important symbols/config:** Replaces ASCII positions with `§`, `ÄÖÜ`, `äöü`, `ß`.
- **Dependencies/integration role:** Historic German 7-bit system compatibility.
- **Risks/study notes:** Punctuation/code characters at replaced positions are unavailable; unsafe for programming text in this encoding.

### `DS_2089`
- **Purpose:** Danish ISO646 variant (`ISO646-DK`, alias `DK`).
- **Important symbols/config:** ASCII substitutions for `ÆØÅ` and lowercase `æøå` at bracket/brace positions.
- **Dependencies/integration role:** Legacy Danish/Norwegian 7-bit interchange.
- **Risks/study notes:** Breaks ASCII bracket characters; tooling/parsers may fail if mis-decoded.

### `EBCDIC-AT-DE`
- **Purpose:** EBCDIC German/Austrian variant from IBM 3270 references.
- **Important symbols/config:** Full EBCDIC control-plane mapping (nonlinear byte layout), German letters (`ÄÖÜäöüß`) and locale punctuation.
- **Dependencies/integration role:** Mainframe/3270 data exchange for AT/DE regional text.
- **Risks/study notes:** EBCDIC control bytes differ radically from ASCII; accidental binary/text treatment causes severe corruption.

### `EBCDIC-AT-DE-A`
- **Purpose:** Alternate AT/DE EBCDIC variant (“-A” layout).
- **Important symbols/config:** Same control structure, different graphic placements (e.g., `|`, `¬`, umlaut letters moved across punctuation slots).
- **Dependencies/integration role:** Needed for systems expecting the alternate code page flavor.
- **Risks/study notes:** High confusion risk with non-`-A` variant; diff-focused validation is essential.

### `EBCDIC-CA-FR`
- **Purpose:** Canadian French EBCDIC variant.
- **Important symbols/config:** EBCDIC control framework plus French accented set (`éèêëîïôûùç`, uppercase counterparts) mapped to regional byte slots.
- **Dependencies/integration role:** Mainframe French-Canadian text compatibility.
- **Risks/study notes:** Accents occupy punctuation-like positions; conversion to modern UTF-8 must be table-driven, not heuristic.

### `EBCDIC-DK-NO`
- **Purpose:** Danish/Norwegian EBCDIC variant.
- **Important symbols/config:** Regional letters `ÆØÅ/æøå`, currency sign, and standard EBCDIC controls.
- **Dependencies/integration role:** Nordic mainframe interoperability.
- **Risks/study notes:** Often confused with `-A`; character placement differences affect round-trip fidelity.

### `EBCDIC-DK-NO-A`
- **Purpose:** Alternate DK/NO EBCDIC layout.
- **Important symbols/config:** Same family as above but with shifted symbols (`|`, `¬`, broken bar, national letters at different slots).
- **Dependencies/integration role:** Supports installations using alternate national keyboard/display conventions.
- **Risks/study notes:** Must not substitute for non-`-A`; byte-equality tests across both are misleading.

### `EBCDIC-ES`
- **Purpose:** Spanish EBCDIC variant.
- **Important symbols/config:** Includes `ñ/Ñ`, peseta sign, and Spanish punctuation placements on EBCDIC graph positions.
- **Dependencies/integration role:** Legacy ES mainframe text transport.
- **Risks/study notes:** Mixed use of currency/punctuation bytes can produce false positives in charset detection.

### `EBCDIC-ES-A`
- **Purpose:** Alternate Spanish EBCDIC variant.
- **Important symbols/config:** Shares ES controls; differs in placements such as broken bar and `ñ/Ñ` slotting.
- **Dependencies/integration role:** Variant-specific conversion for alternate IBM national tables.
- **Risks/study notes:** Very easy to decode as plain `EBCDIC-ES` and get subtle punctuation/name corruption.

### `EBCDIC-ES-S`
- **Purpose:** Another Spanish EBCDIC variant (“S” flavor).
- **Important symbols/config:** Similar to ES but with different currency/symbol decisions (e.g., dollar usage vs peseta slotting patterns).
- **Dependencies/integration role:** Supports specific Spanish deployment conventions.
- **Risks/study notes:** Three-way ES/ES-A/ES-S distinction is a recurring migration hazard.

### `EBCDIC-FI-SE`
- **Purpose:** Finnish/Swedish EBCDIC variant.
- **Important symbols/config:** Nordic letters `ÅÄÖ/åäö`, plus `é/É` placements; EBCDIC controls preserved.
- **Dependencies/integration role:** Nordic mainframe locale interoperability.
- **Risks/study notes:** Similar to DK/NO families but not identical; incorrect substitution affects personal/company names.

### `EBCDIC-FI-SE-A`
- **Purpose:** Alternate FI/SE EBCDIC layout.
- **Important symbols/config:** Repositions Nordic letters and symbols relative to non-`-A`; includes broken bar/not-sign placement changes.
- **Dependencies/integration role:** Needed for systems configured with alternate keyboard/display maps.
- **Risks/study notes:** Non-`-A` vs `-A` confusion creates low-visibility punctuation defects.

### `EBCDIC-FR`
- **Purpose:** French EBCDIC variant.
- **Important symbols/config:** French diacritics (`éèàùç`) and locale signs (`£`, degree, section) mapped into EBCDIC graph area.
- **Dependencies/integration role:** Legacy FR mainframe text workflows.
- **Risks/study notes:** Limited accented repertoire versus modern French needs; transcoding may be lossy for unseen characters.

### `EBCDIC-IS-FRISS`
- **Purpose:** Icelandic EBCDIC set (`FRISS`) from local institutional source.
- **Important symbols/config:** Contains Icelandic letters `Ð/ð`, `Þ/þ`, `Ý/ý`, `Æ/æ`, plus accented vowels; control plane is simpler/non-C1-heavy compared to IBM regional EBCDIC files.
- **Dependencies/integration role:** Specialized Icelandic legacy data compatibility.
- **Risks/study notes:** Not a drop-in replacement for IBM EBCDIC national pages; provenance is non-IBM and mappings are unique.

### `EBCDIC-IT`
- **Purpose:** Italian EBCDIC variant.
- **Important symbols/config:** Italian accented letters (`àèéìòù`, `ç`) and local symbols (`£`, `§`) in EBCDIC graph slots.
- **Dependencies/integration role:** Italian mainframe text interoperability.
- **Risks/study notes:** Accent coverage reflects legacy business text, not full modern Unicode expectations.

### `EBCDIC-PT`
- **Purpose:** Portuguese EBCDIC variant (provided snippet is mapping body).
- **Important symbols/config:** Includes `ã/Ã`, `õ/Õ`, `ç/Ç`, acute accent placement; standard EBCDIC control block.
- **Dependencies/integration role:** PT legacy data exchange in IBM-style ecosystems.
- **Risks/study notes:** In provided view, metadata/header lines are missing, so parser assumptions should be verified against full file.

### `EBCDIC-UK`
- **Purpose:** UK EBCDIC variant.
- **Important symbols/config:** UK `£` plus common EBCDIC symbols (`¬`, broken bar, overline).
- **Dependencies/integration role:** Regional mainframe compatibility for UK datasets.
- **Risks/study notes:** Differs from US mainly in symbol slots; currency sign mistakes are common when wrong variant is chosen.

### `EBCDIC-US`
- **Purpose:** US EBCDIC baseline-style variant.
- **Important symbols/config:** Standard EBCDIC control mappings with ASCII-like alnum allocation in EBCDIC zones; includes `~`, `|`, `¬`, broken bar placements.
- **Dependencies/integration role:** Frequently used reference EBCDIC mapping for conversion tables.
- **Risks/study notes:** Treated as “default EBCDIC,” but still incompatible with many national EBCDIC pages byte-for-byte.

### `ECMA-CYRILLIC`
- **Purpose:** 8-bit ECMA/ISO-IR-111 Cyrillic encoding with full C1 control set.
- **Important symbols/config:** ASCII in 0x00–0x7F; C1 controls at 0x80–0x9F; Cyrillic letters (including Serbian/Ukrainian/Byelorussian extensions) in 0xA0–0xFF.
- **Dependencies/integration role:** Historical Cyrillic interchange and locale support in glibc.
- **Risks/study notes:** Multiple Cyrillic standards exist (KOI8, ISO-8859-5, CP866); misidentification causes systematic but readable-looking corruption.

### `ES`
- **Purpose:** Spanish ISO646 national variant (`ISO646-ES`, `ISO-IR-17`).
- **Important symbols/config:** 7-bit ASCII base with substitutions for `£`, `§`, inverted punctuation, `Ñ/ñ`, `ç`.
- **Dependencies/integration role:** Legacy Spanish terminals/files requiring 7-bit national set behavior.
- **Risks/study notes:** Non-ASCII substitutions at punctuation positions break source/config text portability.

### `ES2`
- **Purpose:** Alternate Spanish ISO646 variant (`ISO646-ES2`, `ISO-IR-85`).
- **Important symbols/config:** Similar to `ES` but includes bullet at `0x40`, uppercase/lowercase cedilla placements, and accent/diaeresis in replacement slots.
- **Dependencies/integration role:** Supports a second historical Spanish national variant.
- **Risks/study notes:** `ES` vs `ES2` differences are subtle but impactful; normalization to UTF-8 should preserve exact source variant provenance.

