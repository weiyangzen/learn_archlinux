# Research: sources/input/fcitx5/src/modules/emoji/data/CMakeLists.txt

Source group: `group-022595-a1bda0906374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/CMakeLists.txt`
- **Purpose:** Collects all `*.dict` files in this directory and installs them as emoji data assets.
- **Important symbols/config:**  
  - `file(GLOB DICT_FILES *.dict)` dynamically picks every dictionary file.  
  - `install(FILES ... DESTINATION ${FCITX_INSTALL_PKGDATADIR}/emoji/data COMPONENT config)` places them under Fcitx package data.
- **Dependencies:** Requires CMake and a higher-level definition of `FCITX_INSTALL_PKGDATADIR`.
- **Integration role:** Build-time packaging bridge between generated locale dictionaries and runtime emoji module data lookup.
- **Risks:**  
  - `GLOB` is convenient but less explicit; newly added/removed dicts are implicit.  
  - Install destination correctness depends on global install dir config.
- **Study notes:** Confirm how `config` component is packaged by distro/build scripts and whether all needed locales are present after install.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/README.md`
- **Purpose:** Documents provenance of dictionary data.
- **Important symbols/config:** Mentions Unicode CLDR and `unicode.org/Public/emoji` as sources.
- **Dependencies:** Upstream Unicode datasets and the generator pipeline (not shown here).
- **Integration role:** Traceability note for maintainers and license/data-refresh workflows.
- **Risks:** No version pinning/date here; reproducibility of exact dict content is unclear from this file alone.
- **Study notes:** Find the generator script and exact Unicode/CLDR version mapping used for these binaries.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/af.dict`
- **Purpose:** Locale dictionary payload for `af` (Afrikaans) emoji metadata/search terms.
- **Important symbols/config:** Binary blob; appears compressed/serialized (starts with binary header then `x�`-style zlib stream signature).
- **Dependencies:** Runtime loader in Fcitx emoji module must understand this binary format.
- **Integration role:** Language-specific emoji lookup/autocomplete resource.
- **Risks:** Opaque binary prevents review/diff readability; corruption or format mismatch would surface only at runtime.
- **Study notes:** Use generator/decompiler tooling or module loader code to inspect schema (likely compressed compiled dictionary).

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/am.dict`
- **Purpose:** Locale dictionary payload for `am` (Amharic).
- **Important symbols/config:** Binary compressed/serialized data; no plaintext entries visible.
- **Dependencies:** Same binary format contract as other `*.dict` files.
- **Integration role:** Provides Amharic emoji keyword/name mapping for the emoji module.
- **Risks:** Hard to validate linguistic quality without regeneration/decode pipeline; binary-only review limits QA.
- **Study notes:** Verify locale coverage/fallback behavior in module when `am` is selected.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/ar.dict`
- **Purpose:** Locale dictionary payload for `ar` (Arabic).
- **Important symbols/config:** Large binary compressed stream; likely richer dataset due language coverage size.
- **Dependencies:** Fcitx emoji dictionary reader + Unicode-derived generation inputs.
- **Integration role:** Core Arabic emoji search/annotation resource.
- **Risks:** Potential RTL/tokenization edge cases cannot be assessed from binary artifact alone.
- **Study notes:** Check runtime normalization/token matching logic for Arabic script (diacritics/forms) in loader/search code.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/ar_SA.dict`
- **Purpose:** Locale dictionary payload for regional variant `ar_SA`.
- **Important symbols/config:** Very small binary blob relative to `ar.dict`; likely compact override/alias/specialized subset.
- **Dependencies:** Loader likely supports locale hierarchy (`ar_SA` vs `ar` fallback).
- **Integration role:** Region-specific data hook for Saudi Arabic locale.
- **Risks:** If fallback handling is wrong, tiny file may give incomplete results instead of inheriting base `ar`.
- **Study notes:** Validate exact locale resolution path in emoji module (`ar_SA` -> `ar` fallback semantics).

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/as.dict`
- **Purpose:** Locale dictionary payload for `as` (Assamese).
- **Important symbols/config:** Binary compressed dictionary blob.
- **Dependencies:** Same format/generator/runtime reader chain.
- **Integration role:** Assamese emoji query terms and labels at runtime.
- **Risks:** Translation/keyword completeness cannot be checked by plain repository diff.
- **Study notes:** Compare generated size/entry count (via tooling) against neighboring Indic locales for anomaly detection.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/ast.dict`
- **Purpose:** Locale dictionary payload for `ast` (Asturian).
- **Important symbols/config:** Binary compressed/serialized artifact.
- **Dependencies:** Unicode source datasets + Fcitx dict loader.
- **Integration role:** Asturian-specific emoji search resource.
- **Risks:** Small/medium locale resources may lag upstream CLDR updates if generator refresh is irregular.
- **Study notes:** Track CLDR update cadence and whether `ast` gets full keyword coverage in each refresh.

---

### FILE: `sources/input/fcitx5/src/modules/emoji/data/az.dict`
- **Purpose:** Locale dictionary payload for `az` (Azerbaijani).
- **Important symbols/config:** Binary compressed dict; appears to follow same header+deflate pattern as peers.
- **Dependencies:** Shared dict schema contract with emoji module.
- **Integration role:** Azerbaijani emoji naming/keyword lookup.
- **Risks:** Any format-version change in generator/loader can silently break all locale files including this one.
- **Study notes:** Locate format versioning checks in loader code and confirm backward compatibility policy for shipped dicts.

