# Research: sources/desktop/gtk/testsuite/gdk/bad-image-data/bug784903-overflow-dimensions.tiff

Source group: `group-010740-25e02e7d0360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/CVE-2017-2862.jpg`
- **Purpose:** Malformed JPEG test artifact, likely tied to regression/security coverage for CVE-2017-2862 (from filename).
- **Important symbols/config:** JPEG markers are visible (`0xFF C0`/SOF-style structure, Huffman/scan-like blocks), but structure appears truncated/corrupted.
- **Dependencies:** Exercised through GTK/GDK image loading path, typically via JPEG loader stack (GdkPixbuf + JPEG codec backend).
- **Integration role:** Negative test input to ensure loader rejects bad data safely instead of crashing or overrunning buffers.
- **Risks:** Parser edge cases around segment length handling, marker parsing, and short/truncated stream assumptions.
- **Study notes:** Locate test harness references to this exact filename and confirm expected outcome is graceful failure (error return, no crash, no leak).

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/bug780269.tif`
- **Purpose:** TIFF crash/regression reproducer for bug 780269.
- **Important symbols/config:** Starts with little-endian TIFF magic (`II*`), includes IFD-like tag entries with suspicious/irregular values and embedded compressed/opaque payload.
- **Dependencies:** TIFF decoder path in GDK/GdkPixbuf, usually with libtiff-backed parsing behavior.
- **Integration role:** Guards against previously reported parser failure for specific TIFF metadata/layout.
- **Risks:** IFD offset/tag-count misuse, malformed field types/counts, integer overflow in strip/tile/size computations.
- **Study notes:** Compare tag/value parsing against decoder bounds checks; verify test asserts deterministic failure path.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/bug784903-overflow-dimensions.tiff`
- **Purpose:** TIFF regression targeting overflow from image dimensions (explicit in filename).
- **Important symbols/config:** TIFF header (`II*`) plus tags that appear to encode extreme dimension-related values (`ImageWidth`/`ImageLength`-like fields likely corrupted/oversized).
- **Dependencies:** TIFF load pipeline and any allocation-size math in image surface creation.
- **Integration role:** Ensures oversized or wrapped dimension arithmetic is rejected before allocation/iteration.
- **Risks:** `width * height * channels` overflow, signed/unsigned conversion bugs, OOM/DoS if unchecked.
- **Study notes:** Inspect where decoded dimensions are validated and whether multiplication uses checked arithmetic.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/bug793470-crasher.png`
- **Purpose:** PNG crasher reproducer for bug 793470.
- **Important symbols/config:** PNG signature is present, but chunk ordering/structure is invalid (multiple `IHDR`-like fragments, broken chunk layout).
- **Dependencies:** PNG decoder path (GdkPixbuf/libpng integration).
- **Integration role:** Regression asset to prevent reintroduction of crash on malformed chunk graph.
- **Risks:** State-machine violations in chunk sequencing, length/CRC trust issues, parser re-entry assumptions.
- **Study notes:** Confirm decoder enforces single `IHDR`, valid chunk order, and strict length bounds.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/invalid.1.png`
- **Purpose:** Generic invalid PNG sample for negative-path robustness.
- **Important symbols/config:** Has PNG signature, then nonconforming/randomized payload rather than coherent chunk stream.
- **Dependencies:** PNG identification + parse initialization path.
- **Integration role:** Quick sanity check that clearly invalid data is rejected early and safely.
- **Risks:** False-positive format detection followed by unsafe parsing; potential CPU burn on garbage input.
- **Study notes:** Verify “sniffing” and early chunk validation fail fast with bounded work.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/invalid.2.png`
- **Purpose:** Large/complex malformed PNG used as a heavier invalid-input stress case.
- **Important symbols/config:** Starts as plausible PNG (`IHDR`, `gAMA`, `IDAT`, `IEND` markers appear), but likely contains internally inconsistent lengths/data.
- **Dependencies:** Full PNG decode stages, including compressed image data handling.
- **Integration role:** Exercises deeper decoder paths beyond header validation.
- **Risks:** Inflate/decompression abuse, dimension/stride miscalculation, late-stage state corruption, memory pressure.
- **Study notes:** Track where decode transitions from metadata parsing to pixel materialization; verify all chunk sizes and decompressed bounds are checked.

### `sources/desktop/gtk/testsuite/gdk/bad-image-data/invalid.3.png`
- **Purpose:** Another invalid PNG variant, likely targeting early metadata/chunk validation.
- **Important symbols/config:** Valid PNG signature + `IHDR`/`gAMA`/`sBIT`-like early chunks, but file is partial/truncated in provided view and likely malformed.
- **Dependencies:** PNG chunk parser and metadata validators.
- **Integration role:** Covers parser behavior on partially valid headers followed by invalid/incomplete stream.
- **Risks:** Trusting partial chunk metadata, premature allocation from untrusted dimensions/bit depth.
- **Study notes:** Verify decoder handles truncated metadata sequences with clean error propagation.

### Cross-file integration observations
- **Test-suite role:** This directory is a corpus of hostile image fixtures for GDK image-loading regression and security hardening.
- **Common dependency surface:** Format loaders (JPEG/TIFF/PNG), GdkPixbuf codec bridges, and memory allocation logic driven by parsed metadata.
- **Primary risk themes:** Integer overflow, malformed chunk/tag ordering, truncated stream handling, and decompression/resource exhaustion.
- **Recommended study path:** Map each fixture to its test case, expected error code, and historical bug/CVE reference; then audit corresponding loader guardrails where these files previously triggered crashes.

