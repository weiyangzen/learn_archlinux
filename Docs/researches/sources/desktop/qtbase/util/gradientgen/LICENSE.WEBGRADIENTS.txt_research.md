# Research: sources/desktop/qtbase/util/gradientgen/LICENSE.WEBGRADIENTS.txt

Source group: `group-017468-f53a269b3f00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/gradientgen/.gitignore`
- **Purpose:** Keeps generated/local Node and build artifacts out of VCS.
- **Important symbols/config:** Ignores `node_modules` and `gradientgen` (the compiled CLI binary).
- **Dependencies:** Tied to Node package install workflow and qmake build output naming.
- **Integration role:** Prevents noise when regenerating gradient assets.
- **Risks:** If build output name changes, ignore rule may miss new binaries.
- **Study notes:** Confirms this directory is both a JS toolchain and a small C++ generator build target.

### `sources/desktop/qtbase/util/gradientgen/LICENSE.WEBGRADIENTS.txt`
- **Purpose:** License text for bundled third-party gradient source data.
- **Important symbols/config:** MIT grant + warranty disclaimer; copyright `itmeo`.
- **Dependencies:** Referenced by attribution metadata.
- **Integration role:** Legal compliance for shipping `webgradients.css`-derived presets.
- **Risks:** Must stay paired with attribution JSON and reuse metadata.
- **Study notes:** Distinct from Qt project licensing in generator code.

### `sources/desktop/qtbase/util/gradientgen/README`
- **Purpose:** Regeneration procedure for gradient preset pipeline.
- **Important symbols/config:** 3-stage flow: CSS -> JS (`gradientgen.js`) -> C++ tool (`gradientgen`) output.
- **Dependencies:** Node runtime + qmake-built C++ executable.
- **Integration role:** Operational playbook for maintainers updating presets.
- **Risks:** Docs mention `gradientgen.js enum`, but script expects `enums`; likely stale instruction.
- **Study notes:** Output is stdout-driven at each stage, implying shell redirection-based workflow.

### `sources/desktop/qtbase/util/gradientgen/REUSE.toml`
- **Purpose:** REUSE compliance annotations for licensing metadata.
- **Important symbols/config:** `version = 1`; maps `webgradients.css` to SPDX `MIT` and copyright.
- **Dependencies:** REUSE tooling/CI checks.
- **Integration role:** Machine-readable license provenance for imported CSS data.
- **Risks:** If source file set changes, annotation may become incomplete.
- **Study notes:** Confirms `webgradients.css` is treated as third-party content boundary.

### `sources/desktop/qtbase/util/gradientgen/gradientgen.cpp`
- **Purpose:** Converts JSON gradient definitions into C++ source snippets used by Qt gradient preset internals.
- **Important symbols/config:**
  - `Printer` + `Indenter`: structured code emission with indentation.
  - `GradientStop { double position; int color; }` and `sortByPosition`.
  - `printGradientStops(...)`: emits `switch (QGradient::Preset)` returning `Q_ARRAY_LITERAL(QGradientStop, ...)`.
  - `printGradientData(...)`: emits `static constexpr QGradient::QGradientData[]` entries (`start/end` points).
  - `LICENSE_HEADER`: injected into generated output.
  - `qt_preset_gradient_dummy()`: emits mode-related dummy code (`QGradient::ObjectMode`) likely for compile/link/ABI-side effects.
- **Dependencies:** Qt Core/Gui JSON and color APIs (`QJson*`, `QColor`, `QGradient`), stdin JSON from JS tool.
- **Integration role:** Final generator that produces compile-time C++ tables consumed by Qt GUI gradient preset implementation.
- **Risks:**
  - Assumes JS color ints have no alpha (`Q_ASSERT(qAlpha(stop.color) == 0)`), then forces alpha 255.
  - Non-object JSON entries become zeroed `QGradientData` rows; switch cases are only emitted for valid objects.
  - Relies on enum/index alignment with upstream generated enum values.
- **Study notes:** Defensive sorting of stops suggests tolerated input disorder; generator is intentionally strict on malformed JSON (`qFatal`).

### `sources/desktop/qtbase/util/gradientgen/gradientgen.js`
- **Purpose:** Parses WebGradients CSS and emits either enum declarations or JSON model for C++ generator.
- **Important symbols/config:**
  - Modes: `json` (default), `enums`, `debug`.
  - Dependencies used directly: `lodash`, `postcss`, `postcss-minify-gradients`, `postcss-value-parser`, `parse-color`, `mathjs`.
  - Converts selector to enum-like name via `_.startCase(...).replace(/\s/g, '')`.
  - Supports only single-declaration rules and `linear-gradient(...)` functions with degree angles.
  - Computes gradient vector from angle -> normalized start/end points.
  - Normalizes stop positions to non-decreasing sequence.
- **Dependencies:** Node + npm ecosystem; input CSS structure conventions.
- **Integration role:** Primary parser/normalizer bridging CSS gradients to Qt-friendly structured data.
- **Risks:**
  - README mode mismatch (`enum` vs `enums`).
  - `gradients.push(null)` per rule preserves positional holes for unsupported/duplicate entries; downstream must handle nulls.
  - Duplicate names are skipped in enum list but still consume index slots due placeholder behavior.
  - Angle parsing only accepts explicit `deg`; keyword directions depend on minifier canonicalization.
- **Study notes:** Index semantics appear intentionally tied to CSS order, not compacted valid-only entries.

### `sources/desktop/qtbase/util/gradientgen/gradientgen.pro`
- **Purpose:** qmake project file for building C++ CLI generator.
- **Important symbols/config:** `SOURCES += gradientgen.cpp`, `QT = core gui`, `CONFIG += cmdline`.
- **Dependencies:** qmake/Qt build system with Core and Gui modules.
- **Integration role:** Enables building the second stage tool in the regeneration chain.
- **Risks:** Build instructions tied to qmake-era flow; modernization elsewhere could desync docs/tooling.
- **Study notes:** Minimal project file; no install/test targets here.

### `sources/desktop/qtbase/util/gradientgen/package-lock.json`
- **Purpose:** Locks exact npm dependency graph for deterministic JS generator behavior.
- **Important symbols/config:** Lockfile v1; pins older package versions (e.g., PostCSS 5.x era).
- **Dependencies:** npm lock resolution; includes transitive packages for parsing/math/color conversion.
- **Integration role:** Stabilizes parsing output across environments when using compatible npm tooling.
- **Risks:** Legacy dependency set may carry security/compatibility debt; newer npm may upgrade lockfile semantics.
- **Study notes:** Confirms toolchain was designed around older Node ecosystem snapshots.

### `sources/desktop/qtbase/util/gradientgen/package.json`
- **Purpose:** Declares JS generator package metadata and direct dependencies.
- **Important symbols/config:** `main: gradientgen.js`; deps on lodash/math/color/postcss parser plugins.
- **Dependencies:** Runtime Node modules required by script.
- **Integration role:** Bootstraps stage-1 CSS parsing pipeline.
- **Risks:** No scripts/engines field; environment expectations are implicit.
- **Study notes:** Version `0.0.1` indicates internal utility, not user-facing package maturity.

### `sources/desktop/qtbase/util/gradientgen/qt_attribution.json`
- **Purpose:** Qt attribution metadata for third-party WebGradients content.
- **Important symbols/config:** `Id`, `QDocModule`, usage statement, homepage/PURL, license mapping, file/license linkage.
- **Dependencies:** Qt’s attribution/documentation/compliance tooling.
- **Integration role:** Formal third-party notice entry tied to `webgradients.css`.
- **Risks:** Drift if upstream source/license details change without metadata update.
- **Study notes:** Explicitly scopes usage to Qt GUI gradient presets.

### `sources/desktop/qtbase/util/gradientgen/webgradients.css`
- **Purpose:** Source dataset of named gradient definitions (180 entries) imported from WebGradients.
- **Important symbols/config:**
  - Class-per-gradient naming (`.warm_flame`, etc.) with numbered comments.
  - Mix of `linear-gradient`, some `radial-gradient`, and some multi-background/blend declarations.
  - Contains duplicate semantic names/selectors patterns (e.g., repeated “Deep Blue” label in comments/selectors context).
- **Dependencies:** Parsed/normalized by `gradientgen.js`.
- **Integration role:** Canonical artistic input from which Qt preset enums/data are generated.
- **Risks:**
  - Non-linear/multi-declaration styles are skipped by current parser, creating index holes.
  - Human-edited CSS changes can alter enum/index stability and generated binary compatibility expectations.
- **Study notes:** CSS corpus is richer than parser support; generator intentionally extracts a supported subset only.

