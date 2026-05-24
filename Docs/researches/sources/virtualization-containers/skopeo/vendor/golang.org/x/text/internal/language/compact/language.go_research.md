# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/language.go

Source group: `group-037665-c62d6a4357b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/compact.go`
- **Purpose:** Core ID-layer helpers for compact language tags (`ID` lookup, parent lookup, ID→`language.Tag` conversion).
- **Important symbols/config:**
  - `type ID uint16`
  - `getCoreIndex(t language.Tag)` maps a `language.Tag` to compact ID via `language.GetCompactCore` + binary search over `coreTags`.
  - `func (id ID) Parent() ID` reads `parents[id]`.
  - `func (id ID) Tag() language.Tag` returns `coreTags[id].Tag()` or `specialTags[...]`.
  - `specialTags` initialized from generated `specialTagsStr` in `init()`.
- **Dependencies:** `sort`, `strings`, `golang.org/x/text/internal/language`, generated `coreTags/parents/specialTagsStr`.
- **Integration role:** Thin runtime API over generated tables (`tables.go`, `parents.go`) used by higher-level compact `Tag` logic.
- **Risks:** `Parent()` has no bounds guard (assumes valid ID); `MustParse` in `init()` will panic if generated special tag data is invalid.
- **Study notes:** Correctness depends on `coreTags` remaining sorted for `sort.Search` exact-match lookup.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/language.go`
- **Purpose:** High-level compact `Tag` model separating language resource selection (`language`) from regional defaults (`locale`), with fallback to full `language.Tag`.
- **Important symbols/config:**
  - `type Tag struct { language ID; locale ID; full fullTag }`
  - `Make(t language.Tag)` compacts tags, with special handling for `u-rg-xxxxzzzz`.
  - `Tag()` reconstructs full `language.Tag`, re-adding `rg` when `language != locale`.
  - `LanguageID`, `RegionalID`, `LanguageTag`, `RegionalTag`, `Parent`, `FromTag`.
  - `FromTag` strips/normalizes variants/extensions, checks special tags, core lookup, maximize fallback, then parent-chain fallback.
- **Dependencies:** `strings`, `golang.org/x/text/internal/language`, plus `coreTags/specialTags`.
- **Integration role:** Main adapter between external/internal `language.Tag` semantics and compact table-backed IDs used by locale/resource code paths.
- **Risks:**
  - `RegionalTag()` builds a `language.Builder` but currently returns `t`, not rebuilt output; this looks suspicious and may be dead/incorrect logic.
  - `FromTag` uses linear scan over `specialTags` (small today, but non-constant cost).
  - Index stability is explicitly not guaranteed (unsafe for persistent storage).
- **Study notes:** Key semantic split: one ID for translation-like language selection, one ID for region-driven defaults.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/parents.go`
- **Purpose:** Generated parent lookup table for compact IDs.
- **Important symbols/config:**
  - `var parents = []ID{ ... }` with **775** elements.
- **Dependencies:** None beyond local `ID` type.
- **Integration role:** Used directly by `ID.Parent()` in `compact.go` for CLDR-style fallback traversal.
- **Risks:** Generated artifact; mismatch with `NumCompactTags` or ID domain would cause panics/out-of-range access.
- **Study notes:** Encodes a compact fallback tree; root is self/zero-linked entries.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/tables.go`
- **Purpose:** Generated canonical compact-tag tables/constants.
- **Important symbols/config:**
  - `CLDRVersion = "32"` (data vintage).
  - `NumCompactTags = 775`.
  - Hundreds of `...Index ID = ...` constants.
  - `coreTags []language.CompactCoreInfo` has **773** entries.
  - `specialTagsStr = "ca-ES-valencia en-US-u-va-posix"` adds 2 non-core tags to reach 775.
- **Dependencies:** `golang.org/x/text/internal/language` (`CompactCoreInfo` encoding).
- **Integration role:** Source of truth for ID assignments used by all files in this package (`getCoreIndex`, named tags, parents mapping).
- **Risks:** CLDR v32 is old; regeneration may reorder IDs and behavior. Any manual edits are unsafe (file is generated).
- **Study notes:** Hex `CompactCoreInfo` values are packed core components (lang/script/region style key space) enabling compact lookup.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/text/internal/language/compact/tags.go`
- **Purpose:** Predeclared convenient `Tag` variables for common languages/locales.
- **Important symbols/config:**
  - `Und`, `English`, `AmericanEnglish`, `SimplifiedChinese`, etc.
  - Each maps to `{language: <index>, locale: <index>}` constants from `tables.go`.
- **Dependencies:** `Tag` type (`language.go`), index constants (`tables.go`).
- **Integration role:** Public-ish ergonomic entry points for callers needing common compact tags without parsing.
- **Risks:** These are package-level vars (not constants); accidental reassignment is possible where accessible.
- **Study notes:** Includes regional/scripted variants (e.g., `es419`, `srLatn`, `zhHans/zhHant`) reflecting CLDR-preferred defaults.

