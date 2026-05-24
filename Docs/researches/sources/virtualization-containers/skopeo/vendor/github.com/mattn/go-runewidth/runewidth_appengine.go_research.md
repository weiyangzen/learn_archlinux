# Research: sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_appengine.go

Source group: `group-037332-7b96d04540b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/LICENSE`
- **Purpose:** Declares MIT license terms for vendored `go-runewidth`.
- **Important symbols/config:** Legal terms only; no code/config symbols.
- **Dependencies:** None.
- **Integration role:** Defines redistribution and warranty terms for this dependency inside `skopeo` vendor tree.
- **Risks:** Compliance risk if copyright + permission notice is not preserved in redistributions.
- **Study notes:** Standard MIT; safe for commercial/internal use with notice retention.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/README.md`
- **Purpose:** High-level package description and basic usage (`StringWidth`).
- **Important symbols/config:** Mentions `runewidth.StringWidth("つのだ☆HIRO") == 12`.
- **Dependencies:** Documentation references badges/GoDoc only.
- **Integration role:** Quick orientation for maintainers auditing vendored dependency behavior.
- **Risks:** README is minimal; does not document edge semantics (graphemes, locale behavior, LUT concurrency).
- **Study notes:** Treat README as entry point, not authoritative spec.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/benchstat.txt`
- **Purpose:** Statistical summary of benchmark delta between `old.txt` and `new.txt`.
- **Important symbols/config:** Bench groups (`String1WidthAll`, `...768`, EastAsian variants; `regular` vs `lut`), geomean speedup ~`-76.41% sec/op`, allocations/bytes reduced to zero.
- **Dependencies:** Output from `benchstat` over Go benchmark runs.
- **Integration role:** Evidence that internal optimizations materially improved runtime and memory behavior.
- **Risks:** Results are environment-specific (`darwin/arm64`, Apple M2); may not generalize to Linux/Windows production profiles.
- **Study notes:** Strong indicator that current code paths removed per-call allocations.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/new.txt`
- **Purpose:** Raw benchmark runs for optimized implementation.
- **Important symbols/config:** Repeated `BenchmarkString1Width*` runs; all show `0 B/op`, `0 allocs/op`; total test runtime `64.455s`.
- **Dependencies:** Go `testing` benchmark harness.
- **Integration role:** Ground truth data behind `benchstat` improvements.
- **Risks:** Single-machine measurement; no variance across CPU/OS/Go versions shown.
- **Study notes:** Throughput roughly 2–5x better than old depending on case; East Asian regular path still slower than LUT path.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/old.txt`
- **Purpose:** Baseline benchmark runs before optimization.
- **Important symbols/config:** High allocation profiles (`~111MB/op` and millions allocs for full-range tests; `~76KB/op` for 768-char tests).
- **Dependencies:** Go benchmark harness.
- **Integration role:** Historical reference for regression/perf comparison.
- **Risks:** Large allocation footprint indicates prior GC pressure risk.
- **Study notes:** Confirms optimization target was allocation elimination and faster width scanning.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth.go`
- **Purpose:** Core rune/string display-width engine and public API wrappers.
- **Important symbols/config:**
  - Globals: `EastAsianWidth`, `StrictEmojiNeutral`, `DefaultCondition`.
  - Struct: `Condition{combinedLut, EastAsianWidth, StrictEmojiNeutral}`.
  - Core funcs: `RuneWidth`, `StringWidth`, `Truncate`, `TruncateLeft`, `Wrap`, `FillLeft`, `FillRight`, `CreateLUT`, plus package-level delegators.
  - Performance helpers: merged tables (`zerowidth`, `widewidth`), ASCII fast path, LUT packing (2 runes/byte, 4 bits each).
  - Env toggle: `RUNEWIDTH_EASTASIAN`.
- **Dependencies:** `os`, `strings`, `unicode/utf8`, and `github.com/clipperhouse/uax29/v2/graphemes` for grapheme cluster iteration.
- **Integration role:** Main vendored functionality likely used by terminal/text formatting paths needing column-accurate Unicode width.
- **Risks:**
  - `CreateLUT` explicitly not concurrency-safe with other operations on same `Condition`.
  - Global mutable `DefaultCondition`/env-driven init can create cross-component behavior coupling.
  - `Wrap` uses `len(s)/w` in `Grow`; `w==0` would panic (divide by zero).
  - Width heuristics for grapheme clusters use first non-zero rune width, which is approximate.
- **Study notes:** Critical optimization point is avoiding grapheme work for pure ASCII and precomputed LUT for hot paths.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_appengine.go`
- **Purpose:** App Engine build-target implementation of locale detection.
- **Important symbols/config:** `IsEastAsian() bool { return false }`.
- **Dependencies:** None.
- **Integration role:** Satisfies platform-specific build with deterministic non-East-Asian mode.
- **Risks:** Forces ambiguous-width chars to non-East-Asian treatment on App Engine even for CJK users.
- **Study notes:** Simple compatibility shim, not locale-aware.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_js.go`
- **Purpose:** JS/Web build-target locale detection stub.
- **Important symbols/config:** `IsEastAsian()` currently always `false`; TODO notes missing web-compatible detection.
- **Dependencies:** None.
- **Integration role:** Enables JS builds while defaulting to non-East-Asian behavior.
- **Risks:** Inaccurate width handling for CJK contexts in web runtimes.
- **Study notes:** Known technical debt explicitly documented by TODO.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_posix.go`
- **Purpose:** POSIX locale-based East Asian mode detection.
- **Important symbols/config:**
  - `reLoc` charset extractor regex.
  - `mblenTable` mapping encodings to multibyte lengths.
  - `isEastAsian(locale string)` heuristic and env precedence (`LC_ALL` → `LC_CTYPE` → `LANG`).
  - Explicit `C`/`POSIX` locale exclusion.
- **Dependencies:** `os`, `regexp`, `strings`.
- **Integration role:** Sets default `EastAsianWidth` behavior in non-Windows/non-JS builds.
- **Risks:**
  - Heuristic-based mapping can misclassify unusual locales/charsets.
  - Assumes non-empty charset string when indexed (`charset[0]`) after parsing; malformed locale strings are a potential edge case to audit.
- **Study notes:** Locale suffix `@cjk_narrow` is a deliberate override to force narrow behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_table.go`
- **Purpose:** Generated Unicode interval tables used for width classification.
- **Important symbols/config:** `combining`, `doublewidth`, `ambiguous`, `narrow`, `neutral`, `emoji` tables (code-generated; do not edit manually).
- **Dependencies:** Consumed by `runewidth.go` binary-search lookups and merged tables.
- **Integration role:** Canonical data source determining width outcomes for all runes.
- **Risks:**
  - Large static data impacts binary size/memory footprint.
  - Unicode-version drift if generation script/data are not refreshed during dependency updates.
- **Study notes:** Any correctness investigation should start by checking interval membership here plus East Asian mode flags.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-runewidth/runewidth_windows.go`
- **Purpose:** Windows-specific East Asian mode detection.
- **Important symbols/config:**
  - Uses `kernel32.GetConsoleOutputCP`.
  - Special-case `WT_SESSION` (Windows Terminal) to always return `false`.
  - Treats code pages `932, 51932, 936, 949, 950` as East Asian.
- **Dependencies:** `os`, `syscall`.
- **Integration role:** Controls ambiguous-width behavior in Windows console contexts.
- **Risks:**
  - Heuristic tied to console code page and `WT_SESSION`; may not match actual font/rendering setup.
  - `syscall.NewLazyDLL`-based API assumptions depend on Windows environment behavior.
- **Study notes:** Design explicitly prioritizes Windows Terminal behavior over legacy code-page inference.

