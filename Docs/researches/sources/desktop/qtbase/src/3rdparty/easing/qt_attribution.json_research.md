# Research: sources/desktop/qtbase/src/3rdparty/easing/qt_attribution.json

Source group: `group-013892-1167f9d4c0c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/easing/LICENSE`
- **Purpose**: Canonical third-party license text for Robert Penner easing equations.
- **Important configuration/symbols**: N/A (legal artifact).
- **Dependencies**: None (standalone legal file).
- **Integration role**: Satisfies redistribution requirements for bundled `easing.cpp` inside Qt’s 3rdparty tree.
- **Risks**:
  - Omitting this file from source/binary distributions would violate BSD-3-Clause conditions.
  - “No endorsement” clause must be respected in product/marketing material.
- **Study notes**: Standard BSD-3-Clause grant + warranty disclaimer; no copyleft obligations.

### `sources/desktop/qtbase/src/3rdparty/easing/REUSE.toml`
- **Purpose**: REUSE metadata mapping SPDX licensing/copyright to source file(s).
- **Important configuration/symbols**:
  - `version = 1`
  - Annotation path: `easing.cpp`
  - `SPDX-License-Identifier = "BSD-3-Clause"`
  - `SPDX-FileCopyrightText = "Copyright (c) 2001 Robert Penner"`
- **Dependencies**: REUSE/SPDX tooling conventions.
- **Integration role**: Enables automated license compliance scans to classify this vendored code correctly.
- **Risks**:
  - Drift if additional files are added but not annotated.
  - Wrong precedence/path patterns can mis-tag files in compliance pipelines.
- **Study notes**: Minimal, targeted annotation; currently scoped only to `easing.cpp`.

### `sources/desktop/qtbase/src/3rdparty/easing/easing.cpp`
- **Purpose**: Implementation of many easing/tweening curves (Penner-style plus Qt-specific curve variants) over normalized progress input.
- **Important symbols/configuration**:
  - Math constants fallback: `M_PI`, `M_PI_2`.
  - Qt types/functions: `qreal`, `qSin`, `qCos`, `qPow`, `qAsin`, `qFabs`, `qMin`, `qMax`.
  - Curve families:
    - Polynomial: `easeIn/Out/InOut/OutIn` for Quad/Cubic/Quart/Quint.
    - Trig: Sine variants.
    - Exponential, Circular.
    - Parameterized: Elastic (`a`, `p`), Back (`s`), Bounce (`a`) with helper functions.
    - Qt-specific: `easeInCurve`, `easeOutCurve`, `easeSineCurve`, `easeCosineCurve`, plus helpers `qt_sinProgress`, `qt_smoothBeginEndMixFactor`.
- **Dependencies**:
  - `QtCore/qmath.h` and `<math.h>`.
  - `QT_USE_NAMESPACE` (Qt namespace macros).
- **Integration role**:
  - Third-party easing core used by Qt Core easing behavior (attribution says QEasingCurve usage).
  - Provides pure functional curve evaluators likely wired elsewhere via function-pointer/table mapping.
- **Risks**:
  - Numerical edge behavior near `t=0/1` handled ad hoc with fudge constants (`0.001`, `1.001`, `0.0005`, `1.0005`); can affect exact endpoint continuity.
  - Domain assumptions: many formulas expect normalized `t` in `[0,1]`; out-of-range input can produce overshoot/NaN-sensitive behavior (`sqrt`, asin paths).
  - Mixed float literals (`2.0f`) with `qreal` may produce subtle precision differences when `qreal` is `double`.
  - Entire API is `static` functions, so linkage/selection logic must exist externally in Qt code.
- **Study notes**:
  - “OutIn” variants are mostly compositional wrappers combining corresponding Out and In halves.
  - Elastic/Back/Bounce are the most parameter-sensitive and most likely to show visual regressions if ported/refactored.
  - Qt-specific curve comments note nonstandard endpoint behavior for sine/cosine curve helpers; callers must not assume strict 0→1 mapping for every function.

### `sources/desktop/qtbase/src/3rdparty/easing/qt_attribution.json`
- **Purpose**: Qt attribution metadata for this vendored third-party component.
- **Important symbols/configuration**:
  - `Id: "easing"`, `Name`, `QDocModule: "qtcore"`.
  - `QtUsage: "Used in Qt Core (QEasingCurve)."`
  - License metadata: `LicenseId: "BSD-3-Clause"`, `LicenseFile: "LICENSE"`.
  - Upstream reference: `Homepage`.
- **Dependencies**: Qt attribution/documentation/compliance tooling that ingests this JSON schema.
- **Integration role**: Central metadata bridge connecting source file, usage context, and legal attribution in Qt release/compliance outputs.
- **Risks**:
  - Stale homepage (HTTP URL) or stale file mapping if source layout changes.
  - If attribution fields diverge from actual bundled code/license, downstream notices may be incorrect.
- **Study notes**: Declares no PURL/CPE relevance; positions this as a finalized legal attribution entry for QtCore usage.

