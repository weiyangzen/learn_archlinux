# Research: sources/desktop/plasma-desktop/emojier/data/zh_Hant_HK.dict

Source group: `group-011857-bbba9bfb87a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/plasma-desktop/emojier/data/zh.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/zh.dict)
- **Purpose:** Simplified Chinese emoji annotation dictionary for Emojier search/tooltips.
- **Important symbols/config:** Locale key is `zh`; file is a `qCompress`ed `QDataStream` payload (Qt 5.15, little-endian) deserialized by `EmojiDict::load`.
- **Dependencies:** Loaded via `QStandardPaths::locate(..., "plasma/emoji/zh.dict")`; installed by data `CMakeLists.txt` glob install.
- **Integration role:** Merge order is `en.dict` first, then more specific dicts overwrite matching emoji text while keeping fallback description; for `zh`, practical chain is `zh -> en`.
- **Risks:** Binary corruption/truncation is weakly validated (no strict schema/version marker beyond stream settings); stale translations if regenerated data lags Unicode/CLDR.
- **Study notes:** The provided bytes are binary/compressed, so semantic entries are not human-readable without decoding tool/script.

## [sources/desktop/plasma-desktop/emojier/data/zh_Hant.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/zh_Hant.dict)
- **Purpose:** Traditional Chinese dictionary used directly for `zh_Hant` locales and as the `zh-TW` special-case target.
- **Important symbols/config:** `specialCases` maps `zh-TW -> zh_Hant` before filename resolution.
- **Dependencies:** Same binary format/loader path as other `.dict` files; content produced by `update-emoji-data.py` from CLDR + `emoji-test.txt`.
- **Integration role:** Typical chain for Taiwan users: `zh_Hant -> zh -> en`.
- **Risks:** If this file is missing or sparse, users fall back to generic `zh`/`en`, reducing locale-specific keyword quality.
- **Study notes:** Useful for validating Traditional Chinese search relevance separately from Hong Kong-specific terms.

## [sources/desktop/plasma-desktop/emojier/data/zh_Hant_HK.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/zh_Hant_HK.dict)
- **Purpose:** Hong Kong Traditional Chinese dictionary variant.
- **Important symbols/config:** `specialCases` maps `zh-HK -> zh_Hant_HK`; underscore fallback then tries parent locales.
- **Dependencies:** Resolved through BCP47 normalization (`-` to `_`) and filesystem lookup under `plasma/emoji/`.
- **Integration role:** Fallback chain is `zh_Hant_HK -> zh_Hant -> zh -> en`, enabling HK-specific terms to override broader Traditional Chinese.
- **Risks:** Locale layering can hide regressions (HK overrides may silently disappear if file not found); binary format changes would break load if generator/reader drift.
- **Study notes:** Best candidate to inspect when HK users report mismatched Cantonese/HK wording.

## [sources/desktop/plasma-desktop/emojier/data/zu.dict](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/emojier/data/zu.dict)
- **Purpose:** Zulu emoji annotation dictionary.
- **Important symbols/config:** Locale key is `zu`; no special-case mapping, so direct lookup.
- **Dependencies:** Same `qUncompress + QDataStream` load path and install mechanism.
- **Integration role:** Fallback chain is `zu -> en`; localized entries override English where present.
- **Risks:** CLDR coverage for some locales can be partial (generator skips entries without `tts` description), so search quality may depend heavily on English fallback.
- **Study notes:** For quality checks, compare hit ranking/annotations against `en.dict` to spot missing/weak localized keywords.

