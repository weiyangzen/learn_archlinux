# Research: sources/desktop/glib/gio/tests/thumbnails/header-and-chunk-size.png

Source group: `group-009812-d0defad0618a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/tests/thumbnails/bad-header.png`
- **Purpose:** Negative fixture with a corrupted PNG signature (`PONG` instead of `PNG`).
- **Important symbols/config:** Contains thumbnail-like `tEXt` keys (`Thumb::Image::Width/Height`, `Thumb::URI`, `Thumb::MTime`) but file header is invalid.
- **Dependencies:** Exercises low-level PNG signature validation before metadata parsing.
- **Integration role:** Confirms thumbnail loader rejects non-PNG magic even if internal chunks look plausible.
- **Risks:** If parser trusts chunk scanning before signature check, malformed files could be misclassified.
- **Study notes:** Good first gate test for “fail fast on magic bytes”.

### `sources/desktop/glib/gio/tests/thumbnails/empty-key.png`
- **Purpose:** Negative fixture for malformed text key handling.
- **Important symbols/config:** `tEXt` entry shows an empty/shifted key (`\0humb::URI` pattern visible), while other `Thumb::*` fields exist.
- **Dependencies:** PNG `tEXt` chunk parser and key/value tokenization.
- **Integration role:** Verifies metadata extractor rejects/ignores invalid key names.
- **Risks:** Weak key validation may accept corrupted metadata and produce wrong URI mapping.
- **Study notes:** Focus on behavior for empty key, leading NUL, or key normalization edge cases.

### `sources/desktop/glib/gio/tests/thumbnails/header-and-chunk-size.png`
- **Purpose:** Minimal/truncated fixture for chunk-size boundary handling.
- **Important symbols/config:** Contains PNG signature + partial `IHDR` start only.
- **Dependencies:** Chunk length read and bounds checks.
- **Integration role:** Tests parser behavior when length/type exists but body is incomplete.
- **Risks:** Classic out-of-bounds/read-past-end risk if size is trusted.
- **Study notes:** Useful for fuzz-style “short file” regression coverage.

### `sources/desktop/glib/gio/tests/thumbnails/header-only.png`
- **Purpose:** Minimal invalid fixture with only PNG header bytes.
- **Important symbols/config:** Signature present; no chunks.
- **Dependencies:** Parser’s requirement for mandatory `IHDR`.
- **Integration role:** Ensures early EOF is handled cleanly.
- **Risks:** Could trigger misleading “valid PNG” state if chunk presence is not enforced.
- **Study notes:** Baseline truncated-file test.

### `sources/desktop/glib/gio/tests/thumbnails/huge-chunk-size.png`
- **Purpose:** Negative fixture for oversized chunk-length handling.
- **Important symbols/config:** Appears to include altered chunk size near `Thumb::URI` text chunk; other metadata resembles `valid.png`.
- **Dependencies:** Integer/buffer bounds validation for PNG chunk lengths.
- **Integration role:** Confirms parser rejects unreasonable lengths without allocating/reading excessively.
- **Risks:** Integer overflow, memory pressure, or denial-of-service if unchecked.
- **Study notes:** Check for explicit max length guards and safe arithmetic.

### `sources/desktop/glib/gio/tests/thumbnails/mtime-zero.png`
- **Purpose:** Edge-case fixture for timestamp metadata semantics.
- **Important symbols/config:** `Thumb::MTime` is `"0"`; URI points to `file:///tmp/mtime-zero.png`; `Thumb::Size` appears absent.
- **Dependencies:** Thumbnail freshness/validation logic using mtime metadata.
- **Integration role:** Tests whether zero mtime is treated as invalid, unknown, or acceptable.
- **Risks:** Incorrect cache hit/miss behavior if `0` is mishandled.
- **Study notes:** Compare code path to normal positive mtime fixtures.

### `sources/desktop/glib/gio/tests/thumbnails/no-text-data.png`
- **Purpose:** Negative/neutral fixture with image data but no visible thumbnail `Thumb::*` text metadata.
- **Important symbols/config:** Standard PNG chunks (`IHDR`, `pHYs`, `tIME`, `IDAT`) visible; no `Thumb::` keys in snippet.
- **Dependencies:** Metadata presence checks separate from image decode validity.
- **Integration role:** Ensures “valid PNG” does not imply “valid thumbnail metadata”.
- **Risks:** Parser might incorrectly accept plain PNG as thumbnail cache entry.
- **Study notes:** Distinguish structural PNG validity from thumbnail-spec validity.

### `sources/desktop/glib/gio/tests/thumbnails/overlong-value.png`
- **Purpose:** Negative fixture for value-format validation in text metadata.
- **Important symbols/config:** `Thumb::URI` value includes embedded NUL/extra token (`...valid.png\0LONG\0` visible).
- **Dependencies:** String termination rules and strict value parsing for `tEXt`.
- **Integration role:** Verifies parser rejects overlong/compound values for canonical keys.
- **Risks:** Truncation bugs can hide trailing attacker-controlled data; mismatch between displayed vs stored URI.
- **Study notes:** Check whether parser requires full-consumed value and forbids embedded NUL.

### `sources/desktop/glib/gio/tests/thumbnails/uri-mismatch.png`
- **Purpose:** Negative fixture for URI consistency checks.
- **Important symbols/config:** Contains `Thumb::URI=file:///tmp/valid-no-size.png` (not matching implied target `uri-mismatch` naming).
- **Dependencies:** Validation comparing requested file URI vs embedded thumbnail URI.
- **Integration role:** Prevents cross-file thumbnail reuse.
- **Risks:** If unchecked, wrong thumbnails may be accepted for unrelated files.
- **Study notes:** Important for cache integrity and spoofing resistance.

### `sources/desktop/glib/gio/tests/thumbnails/valid-no-size.png`
- **Purpose:** Positive/edge fixture likely valid despite missing `Thumb::Size`.
- **Important symbols/config:** Has `Thumb::Image::Width/Height`, `Thumb::URI`, `Thumb::MTime`, `Software`; no visible `Thumb::Size`.
- **Dependencies:** Optional-vs-required field policy in validator.
- **Integration role:** Confirms acceptance rules when size metadata is absent.
- **Risks:** Ambiguous spec interpretation could cause false rejects or weak validation.
- **Study notes:** Compare expected outcome with `valid.png` to infer required key set.

### `sources/desktop/glib/gio/tests/thumbnails/valid.png`
- **Purpose:** Baseline valid thumbnail fixture.
- **Important symbols/config:** Includes expected `Thumb::*` keys: `URI`, `Size=93654`, `MTime=1382429848`, plus `Image::Width/Height` and `Software=GNOME::ThumbnailFactory`.
- **Dependencies:** Full metadata parser and validator.
- **Integration role:** Control case for positive-path tests; reference fixture for mutated negatives.
- **Risks:** If this baseline fails, parser regression is broad.
- **Study notes:** Use as canonical comparison target for all malformed variants.

