# Research: sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_appengine.go

Source group: `group-027731-c1bea4128cda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/LICENSE`
- **Purpose:** Declares upstream `go-runewidth` licensing terms (MIT).
- **Important symbols/configuration:** MIT grants broad rights (use/modify/distribute/sublicense/sell) with notice-retention requirement.
- **Dependencies:** None.
- **Integration role:** Establishes legal terms for vendored use inside Buildah.
- **Risks:** Compliance risk if copyright/license text is removed from redistributions.
- **Study notes:** Standard permissive license; no copyleft obligations.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/README.md`
- **Purpose:** High-level package description and basic usage (`StringWidth` for display-cell width).
- **Important symbols/configuration:** Example `runewidth.StringWidth("つのだ☆HIRO") == 12`; links to CI/coverage/docs.
- **Dependencies:** Documentation-only; no runtime dependency declarations here.
- **Integration role:** Quick orientation for maintainers auditing vendored behavior.
- **Risks:** README can lag implementation details/performance behavior.
- **Study notes:** Confirms library intent: terminal/display-width correctness, not byte/rune count.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/benchstat.txt`
- **Purpose:** Statistical comparison of old vs new benchmark runs.
- **Important symbols/configuration:** `String1Width*` cases, `regular` vs `lut`, East Asian and non-East Asian paths; geomean speedup ~`-76.41%` time.
- **Dependencies:** Produced by Go benchmarking + `benchstat`.
- **Integration role:** Evidence that recent changes improved throughput and removed allocations.
- **Risks:** Host-specific (`darwin/arm64`, Apple M2); may not generalize to Linux/server CPUs.
- **Study notes:** Biggest signal: all measured cases drop to `0 B/op` and `0 allocs/op`.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/new.txt`
- **Purpose:** Raw benchmark data for optimized implementation.
- **Important symbols/configuration:** All listed benchmark variants report `0 B/op`, `0 allocs/op`; includes East Asian variants and LUT variants.
- **Dependencies:** `go test -bench` output format.
- **Integration role:** Input dataset for `benchstat.txt` “new” column.
- **Risks:** Raw run variance exists; should always compare with paired baseline.
- **Study notes:** Confirms allocation-free behavior across both long and short string workloads.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/old.txt`
- **Purpose:** Raw benchmark data for pre-optimization baseline.
- **Important symbols/configuration:** High allocation counts (`~3.3M allocs/op` for all-chars cases, `2304 allocs/op` for 768-char cases).
- **Dependencies:** `go test -bench` output format.
- **Integration role:** Baseline dataset for regression/perf delta analysis.
- **Risks:** Old measurements include large memory pressure; may hide CPU-only effects.
- **Study notes:** Clear before/after contrast explains the dramatic benchstat deltas.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth.go`
- **Purpose:** Core width engine and public API for rune/string width, truncation, wrapping, and padding.
- **Important symbols/configuration:**
  - Globals: `EastAsianWidth`, `StrictEmojiNeutral`, `DefaultCondition`.
  - Core type: `Condition{EastAsianWidth, StrictEmojiNeutral, combinedLut}`.
  - Key methods: `RuneWidth`, `StringWidth`, `Truncate`, `TruncateLeft`, `Wrap`, `FillLeft`, `FillRight`, `CreateLUT`.
  - Env/config: `RUNEWIDTH_EASTASIAN` overrides locale detection.
  - Performance paths: ASCII fast path and optional packed LUT (`combinedLut`).
- **Dependencies:** `github.com/clipperhouse/uax29/v2/graphemes`, `unicode/utf8`, `os`, `strings`; generated Unicode tables from `runewidth_table.go`.
- **Integration role:** Main runtime behavior used by terminal/text-layout code needing display-cell accuracy across Unicode/East Asian contexts.
- **Risks:**
  - `CreateLUT` is documented non-concurrent; races possible if misused.
  - `handleEnv` mutates global `DefaultCondition`; global state can surprise callers/tests.
  - `TruncateLeft` returns `prefix` when string width `<= w` (potentially non-intuitive if caller expects original string).
  - Comment mismatch (`557055` vs `557056` bytes) may confuse maintainers.
- **Study notes:** Grapheme iteration avoids splitting multi-rune user-visible characters; width heuristic uses first non-zero-width rune in a grapheme cluster.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_appengine.go`
- **Purpose:** App Engine-specific `IsEastAsian` implementation.
- **Important symbols/configuration:** Build tags `appengine`; `IsEastAsian() -> false`.
- **Dependencies:** None beyond package.
- **Integration role:** Platform override used by `handleEnv()` initialization path.
- **Risks:** Always-false behavior may undercount ambiguous-width chars for CJK users on this target.
- **Study notes:** Minimal compatibility stub.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_js.go`
- **Purpose:** JS/WASM-target `IsEastAsian` implementation.
- **Important symbols/configuration:** Build tags `js && !appengine`; TODO comment; returns `false`.
- **Dependencies:** None beyond package.
- **Integration role:** Web-target locale-width fallback.
- **Risks:** Known incomplete locale detection; ambiguous-width handling likely inaccurate for CJK contexts.
- **Study notes:** Explicitly marked as TODO by upstream.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_posix.go`
- **Purpose:** POSIX locale-based East Asian detection.
- **Important symbols/configuration:**
  - Build tags `!windows && !js && !appengine`.
  - `reLoc` parses locale charset segment.
  - `mblenTable` maps encodings to multibyte max length.
  - Env precedence: `LC_ALL` > `LC_CTYPE` > `LANG`; ignores `C`/`POSIX`.
- **Dependencies:** `os`, `regexp`, `strings`.
- **Integration role:** Supplies `IsEastAsian()` for Unix-like builds, feeding core width policy.
- **Risks:**
  - Heuristic charset-based inference can misclassify unusual locale strings.
  - Assumes non-empty charset when indexing `charset[0]`; safe for normal locale input but fragile for malformed edge cases.
- **Study notes:** Honors `@cjk_narrow` suffix to force non-East-Asian ambiguous-width behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_table.go`
- **Purpose:** Generated Unicode interval tables powering width classification.
- **Important symbols/configuration:** Large `table` constants: `combining`, `doublewidth`, `ambiguous`, `narrow`, `neutral`, `emoji`; generated by `script/generate.go`.
- **Dependencies:** Consumed by `inTable` and `RuneWidth` logic in `runewidth.go`.
- **Integration role:** Data backbone for deterministic width decisions and performance-sensitive binary searches.
- **Risks:**
  - Staleness risk as Unicode evolves; requires regeneration when upstream updates.
  - Manual edits discouraged (`DO NOT EDIT`); changes should flow through generator.
- **Study notes:** Table merges in `init()` (`zerowidth`, `widewidth`) reduce runtime lookup overhead.

### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-runewidth/runewidth_windows.go`
- **Purpose:** Windows-specific East Asian detection via console code page.
- **Important symbols/configuration:**
  - Build tags `windows && !appengine`.
  - Uses `kernel32.GetConsoleOutputCP`.
  - Special case: `WT_SESSION` (Windows Terminal) forces `false`.
  - East Asian code pages recognized: `932, 51932, 936, 949, 950`.
- **Dependencies:** `os`, `syscall` (`kernel32` proc call).
- **Integration role:** Platform override for `IsEastAsian()`, affecting ambiguous-width behavior in core API.
- **Risks:**
  - Console code page may not reflect actual rendering context.
  - Windows Terminal hardcoded behavior may diverge from user font/render settings.
- **Study notes:** Conservative approach favors non-East-Asian ambiguous width in modern terminal environments.

