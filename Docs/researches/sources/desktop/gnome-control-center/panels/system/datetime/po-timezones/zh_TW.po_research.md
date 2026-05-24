# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/zh_TW.po

Source group: `group-010120-e155d6542cd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ur.po`
- **Purpose:** Urdu gettext catalog for timezone labels/comments used by GNOME date/time UI.
- **Important symbols/config:** Standard PO header exists, but `Language:` is empty and nearly all `msgstr` are empty; charset declared as `ASCII`; references point to `timezones.h`.
- **Dependencies:** GNU gettext PO pipeline, upstream `timezones.h` msgids, tzdb zone identifiers.
- **Integration role:** Will compile to a locale catalog, but effectively falls back to source English for most/all entries because translations are missing.
- **Risks:** Urdu localization is non-functional; `ASCII` header is suspicious for Urdu script; very old metadata (`POT-Creation-Date: 2010`).
- **Study notes:** Treat as placeholder/incomplete locale; prioritize header/language fix and bulk translation import before relying on it.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/vi.po`
- **Purpose:** Vietnamese timezone translation catalog.
- **Important symbols/config:** UTF-8 header; many translated zone names (often “Châu .../...”), but many `#, fuzzy` markers and many empty `msgstr` for descriptive comments.
- **Dependencies:** gettext tooling, same `timezones.h` keyspace, tz naming conventions.
- **Integration role:** Provides partial Vietnamese localization in picker lists/tooltips/comments.
- **Risks:** Fuzzy entries indicate uncertain mappings; several obvious mismatches (wrong copied targets), so display quality and semantic accuracy are inconsistent; untranslated comments reduce disambiguation quality.
- **Study notes:** Needs fuzzy-resolution pass (`msgattrib --clear-fuzzy` only after real review), plus targeted QA on Argentina/Antarctica/Pacific sections where drift is visible.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/zh_CN.po`
- **Purpose:** Simplified Chinese timezone catalog with broad coverage.
- **Important symbols/config:** `Language: zh_CN`, UTF-8, plural form set (`nplurals=1`), very complete `msgstr` including descriptive comments and abbreviations.
- **Dependencies:** gettext, timezone msgids from `timezones.h`, locale packaging in GNOME control-center.
- **Integration role:** High-quality primary locale for zh_CN users in date/time panel.
- **Risks:** Data vintage is old (2010 POT); some legacy/alias timezone IDs are preserved and may not match modern preferred tzdb naming; possible terminology inconsistency from many historical contributors.
- **Study notes:** This file is the strongest baseline among the four; useful as reference when repairing less complete CJK/Asian locale files.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/zh_TW.po`
- **Purpose:** Traditional Chinese timezone catalog.
- **Important symbols/config:** UTF-8, plural form set, large contributor history; extensive coverage similar to zh_CN; includes localized names and many comment translations.
- **Dependencies:** gettext toolchain, `timezones.h` keys, GNOME datetime panel localization loading.
- **Integration role:** Supplies near-complete zh_TW UX for timezone browsing/selection.
- **Risks:** Some strings keep partial English tokens or awkward transliterations; legacy aliases and old political/region wording may be outdated; metadata has generic project id (`Project-Id-Version: x`).
- **Study notes:** Coverage is strong but consistency pass is warranted (terminology normalization, stale phrasing, and modernization of older transliterations).

