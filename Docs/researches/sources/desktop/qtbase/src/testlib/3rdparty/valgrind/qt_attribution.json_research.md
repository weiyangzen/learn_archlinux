# Research: sources/desktop/qtbase/src/testlib/3rdparty/valgrind/qt_attribution.json

Source group: `group-014705-e25436dc2cf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/LICENSE.txt`
- **Purpose**: Carries the BSD-4-Clause license text governing the bundled Valgrind-derived headers in this directory.
- **Important symbols/configuration**: Legal conditions only; key obligations are attribution retention, origin non-misrepresentation, altered-source marking, and no author-name endorsement.
- **Dependencies**: Referenced by attribution metadata (`qt_attribution.json`) as the canonical license file.
- **Integration role**: Provides redistribution/legal basis for shipping `valgrind_p.h` and `callgrind_p.h` inside Qt Test’s 3rdparty tree.
- **Risks**:
  - BSD-4 advertising/endorsement style constraints are stricter than BSD-2/3; compliance checks must preserve notice text.
  - Easy to incorrectly generalize this license to all of Valgrind (upstream is mostly GPLv2).
- **Study notes**: Confirm packaging pipelines include this file and preserve full notice in source/binary redistributions.

### `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/REUSE.toml`
- **Purpose**: REUSE/SPDX annotation file for machine-readable license metadata.
- **Important symbols/configuration**:
  - `version = 1`
  - Annotation targets: `valgrind_p.h`, `callgrind_p.h`
  - `SPDX-License-Identifier = "BSD-4-Clause"`
  - Copyright holders: Julian Seward, Josef Weidendorfer.
- **Dependencies**: Couples compliance tooling to exact file paths; depends on those files remaining at the annotated location.
- **Integration role**: Enables automated license scanning and SPDX validation in Qt’s compliance workflow.
- **Risks**:
  - Path drift/renames can silently desync license coverage.
  - If additional copied Valgrind files are added without annotation, REUSE completeness breaks.
- **Study notes**: On file moves/additions, update REUSE annotations in the same change.

### `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/callgrind_p.h`
- **Purpose**: Private Valgrind Callgrind client-request header used by code that wants runtime profiling control hooks.
- **Important symbols/configuration**:
  - Include guard `__CALLGRIND_H`
  - Includes `valgrind_p.h` (macro/provider dependency).
  - `enum Vg_CallgrindClientRequest` with ABI warning: order must not change.
  - Macros:
    - `CALLGRIND_DUMP_STATS`
    - `CALLGRIND_DUMP_STATS_AT(pos_str)`
    - `CALLGRIND_ZERO_STATS`
    - `CALLGRIND_TOGGLE_COLLECT`
    - `CALLGRIND_START_INSTRUMENTATION`
    - `CALLGRIND_STOP_INSTRUMENTATION`
  - All macros map to `VALGRIND_DO_CLIENT_REQUEST_STMT(...)`.
- **Dependencies**:
  - Hard dependency on request-base and client-request macros from `valgrind_p.h`.
  - Runtime effect only when running under Valgrind/Callgrind instrumentation.
- **Integration role**: Lets Qt-side code mark profiling phases, toggle collection, and dump profile snapshots without linking directly to Valgrind libs.
- **Risks**:
  - ABI-sensitive enum values: reordering/removal breaks client request protocol.
  - Instrumentation toggles can perturb measurements (cache flush/warmup effects explicitly noted).
  - Header license scope is file-specific BSD; must not be conflated with full upstream project licensing.
- **Study notes**: Next useful check is where these macros are called in Qt testlib to understand profiling boundaries and whether calls are compile-guarded for non-Valgrind runs.

### `sources/desktop/qtbase/src/testlib/3rdparty/valgrind/qt_attribution.json`
- **Purpose**: Qt attribution manifest entry describing third-party Valgrind components bundled in `qttestlib`.
- **Important symbols/configuration**:
  - `Id: "valgrind"`, `Version: "3.25.1"`, `LicenseId: "BSD-4-Clause"`.
  - Declares only `valgrind_p.h` and `callgrind_p.h` as included files.
  - `Comment.License` explicitly says only two upstream files are BSD; rest of Valgrind is GPL.
  - `LicenseFile: "LICENSE.txt"`, plus homepage/PURL metadata.
- **Dependencies**: Must stay consistent with actual vendored files and `REUSE.toml`.
- **Integration role**: Feeds Qt documentation/compliance attribution generation for Qt Test module distribution.
- **Risks**:
  - Metadata drift (version/files/license mismatch) can cause compliance/reporting errors.
  - Minor data-quality issue: `QtUsage` contains typo (`ond MacOS`), which may leak into generated docs.
- **Study notes**: Validate this manifest against current upstream source origins (`include/valgrind.h.in`, `callgrind/callgrind.h`) during dependency updates.

