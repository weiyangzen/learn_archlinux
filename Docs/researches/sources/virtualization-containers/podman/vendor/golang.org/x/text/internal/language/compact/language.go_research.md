# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/language.go

Source group: `group-035890-9a1afa1fec65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/compact.go`
- **Purpose:** Core ID↔`language.Tag` bridge for compact language tags; resolves compact core indices and exposes parent/tag conversion for `ID`.
- **Important symbols/config:**
  - `type ID uint16`: compact identifier type.
  - `getCoreIndex(t language.Tag)`: maps a tag’s `CompactCoreInfo` to `coreTags` via binary search.
  - `(ID).Parent()`: parent lookup through generated `parents` table.
  - `(ID).Tag()`: maps ID to `coreTags` or `specialTags`.
  - `specialTags` initialized from generated `specialTagsStr`.
- **Dependencies:** `sort`, `strings`, and `golang.org/x/text/internal/language`; relies on generated `coreTags`, `parents`, `specialTagsStr`.
- **Integration role:** Low-level utility used by higher `Tag` APIs in this package; ensures compact IDs can be traversed and rehydrated into internal tags.
- **Risks/notes:** Correctness depends on `coreTags` being sorted and aligned with generation logic; malformed `specialTagsStr` would panic via `language.MustParse` during init.
- **Study notes:** Follow `getCoreIndex` + `(ID).Tag()` first to understand the compact encoding/decoding lifecycle.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/language.go`
- **Purpose:** Defines compact `Tag` abstraction (`language` ID + `locale` ID + optional full fallback) and conversion/matching logic from full BCP-47 tags.
- **Important symbols/config:**
  - `type Tag { language ID; locale ID; full fullTag }`: dual-ID model separates linguistic identity from regional override.
  - `Make(language.Tag)`: compacts tags; special-cases `u-rg-xxxxzzzz` regional override.
  - `(Tag).Tag()`: reconstructs internal `language.Tag`, including `rg` extension when locale differs.
  - `FromTag(language.Tag)`: main matcher; strips/normalizes variants/extensions, checks `specialTags`, falls back through parent chain.
  - `LanguageID`, `RegionalID`, `LanguageTag`, `RegionalTag`, `Parent`, `IsCompact`, `MayHaveVariants`, `MayHaveExtensions`.
- **Dependencies:** `strings`, `golang.org/x/text/internal/language`, plus generated `coreTags`/`specialTags`.
- **Integration role:** Main operational API for callers needing stable-ish compact IDs for locale data lookup and fallback.
- **Risks/notes:**
  - `RegionalTag()` builds a `Builder` for non-compact tags but returns `t` instead of built value; appears inconsistent and may be dead/incomplete logic.
  - Matching quality depends on CLDR-derived tables and parent traversal; unsupported/private-use tags collapse to root-ish fallback with `exact=false`.
  - `ID` values are explicitly non-stable over time.
- **Study notes:** Trace `Make` → `FromTag` → fallback parent loop to understand how “exact vs nearest” decisions are made.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/parents.go`
- **Purpose:** Generated parent mapping table from compact ID to compact parent ID.
- **Important symbols/config:**
  - `var parents = []ID{...}` with 775 elements.
  - Commented checksum/size metadata aids generator integrity checks.
- **Dependencies:** Consumed by `(ID).Parent()` in `compact.go`; must stay index-aligned with `NumCompactTags`.
- **Integration role:** Fast O(1) parent traversal for CLDR fallback chains without recomputing parent from structural tag logic each time.
- **Risks/notes:** Any generation mismatch with `tables.go` indices breaks fallback correctness silently.
- **Study notes:** Treat as data artifact; validate only through generator pipeline and cross-table length consistency.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/tables.go`
- **Purpose:** Generated canonical compact-tag dataset: CLDR version, ID constants, core tag encodings, and special-tag string.
- **Important symbols/config:**
  - `CLDRVersion = "32"` (data provenance).
  - `NumCompactTags = 775`.
  - Huge constant block (`afIndex`, `enUSIndex`, etc.) establishes deterministic indices.
  - `coreTags []language.CompactCoreInfo` (773 elements) for main compactable tags.
  - `specialTagsStr = "ca-ES-valencia en-US-u-va-posix"` for non-core variant cases.
- **Dependencies:** `golang.org/x/text/internal/language` type `CompactCoreInfo`; consumed across package for lookup and rehydration.
- **Integration role:** Central lookup tables powering nearly all compact matching and ID conversions.
- **Risks/notes:**
  - Vendor lock to CLDR 32 may lag modern locale changes.
  - Any manual edit is unsafe (generated file contract).
- **Study notes:** Keep in mind split model: 773 `coreTags` + 2 special tags = 775 compact IDs.

### `sources/virtualization-containers/podman/vendor/golang.org/x/text/internal/language/compact/tags.go`
- **Purpose:** Exposes predefined package-level `Tag` variables for common languages/locales.
- **Important symbols/config:**
  - `und` and `Und` root tags.
  - Named aliases like `English`, `AmericanEnglish`, `SimplifiedChinese`, etc., each prebound to generated indices.
- **Dependencies:** Depends on index constants from `tables.go` and `Tag` struct from `language.go`.
- **Integration role:** Convenience entry points for callers to avoid parsing strings or manually constructing tags.
- **Risks/notes:** Semantics tied to generated indices; if tables regenerate, these bindings remain source-level stable names but map to potentially updated data.
- **Study notes:** Useful for quick callsites; for dynamic input handling, `Make`/`FromTag` remains the primary path.

