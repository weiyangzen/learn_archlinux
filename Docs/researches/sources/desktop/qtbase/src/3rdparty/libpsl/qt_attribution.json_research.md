# Research: sources/desktop/qtbase/src/3rdparty/libpsl/qt_attribution.json

Source group: `group-014012-a65577082060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/libpsl/PSL-LICENSE.txt`
- **Purpose**: Full text of **Mozilla Public License 2.0** governing `psl_data.cpp` (Public Suffix List–derived data).
- **Important symbols/configuration**: Core compliance clauses are Sections **3.1/3.2** (source/executable distribution duties), **3.3** (Larger Work + Secondary License compatibility), **5** (termination/reinstatement), and Exhibit A/B notice requirements.
- **Dependencies**: Legal dependency for redistribution; no code/runtime dependency.
- **Integration role**: Provides required license artifact referenced by Qt attribution metadata (`LicenseFile: PSL-LICENSE.txt`).
- **Risks**: Packaging or redistribution that omits source-availability notices / license text can create license non-compliance; patent-assertion termination clause (5.2) is material for legal review.
- **Study notes**: Treat as compliance boundary for the PSL dataset specifically, distinct from BSD-licensed libpsl helper code.

### `sources/desktop/qtbase/src/3rdparty/libpsl/README.txt`
- **Purpose**: Regeneration instructions for embedded PSL artifacts.
- **Important symbols/configuration**: Two canonical generator invocations:
  - C++ output: `src/3rdparty/libpsl/psl_data.cpp`
  - Binary DAFSA testdata output for Qt tests.
- **Dependencies**: `src/3rdparty/libpsl/src/psl-make-dafsa` + upstream `public_suffix_list.dat` from `publicsuffix.org`.
- **Integration role**: Documents provenance and reproducible workflow for updating shipped suffix data used by Qt Network cookie handling.
- **Risks**: Stale `psl_data.cpp` if update workflow is skipped; mismatch risk between generated C++ data and test `.dafsa` artifact if only one command is run.
- **Study notes**: This file is operational runbook material; pair with `qt_attribution.json` version/hash fields during updates.

### `sources/desktop/qtbase/src/3rdparty/libpsl/REUSE.toml`
- **Purpose**: SPDX/REUSE metadata mapping copyright + license identifiers.
- **Important symbols/configuration**:
  - Default annotation (`"**"`): `BSD-3-Clause`, Chromium copyright.
  - Override for `psl_data.cpp`: `MPL-2.0` and PSL-specific copyright.
- **Dependencies**: REUSE/SPDX tooling expectations; no runtime dependency.
- **Integration role**: Enables automated license scanning to distinguish generator code vs generated PSL data licensing.
- **Risks**: Incorrect precedence/path patterns would mislabel licenses, causing compliance report errors.
- **Study notes**: Key distinction: most of directory is BSD-3-Clause, but `psl_data.cpp` is intentionally MPL-2.0.

### `sources/desktop/qtbase/src/3rdparty/libpsl/qt_attribution.json`
- **Purpose**: Qt third-party attribution manifest for both `psl-data` and `libpsl`.
- **Important symbols/configuration**:
  - Entry 1 (`Id: psl-data`): versioned PSL snapshot (`2026-01-16_13-11-47_UTC`), download URL, PURL with SHA1, MPL-2.0 license mapping.
  - Entry 2 (`Id: libpsl`): upstream commit pin for helper sources, BSD-3-Clause metadata.
- **Dependencies**: Qt attribution/documentation/release tooling; ties into license file and source file lists.
- **Integration role**: Canonical compliance + provenance record used for Qt Network third-party disclosures.
- **Risks**: JSON object contains repeated `"Comment"` keys in first entry; strict JSON parsers typically keep only the last one, so earlier comments may be silently lost.
- **Study notes**: Update process is script-coupled (`util/update_public_suffix_list.sh` note); schema changes must be mirrored in script.

### `sources/desktop/qtbase/src/3rdparty/libpsl/qtpatches.diff`
- **Purpose**: Local Qt patch against `psl-make-dafsa` generator.
- **Important symbols/configuration**:
  - Converts generated declarations from `const` to `constexpr` for:
    - sample `dafsa[]` snippets in docs,
    - `kDafsa` byte array in C++ output,
    - `_psl_sha1_checksum` and `_psl_filename` in “plus” output.
- **Dependencies**: Applied on top of imported libpsl tool script; affects generated code shape, not PSL source data.
- **Integration role**: Aligns generated artifacts with Qt/C++ expectations (compile-time constants, stricter constant semantics).
- **Risks**: Upstream drift can make patch fail/rebase poorly; regenerated files may differ from upstream defaults, so reproducibility requires this patch in toolchain.
- **Study notes**: This is a maintenance delta file; during libpsl upgrades, re-validate whether upstream already includes equivalent `constexpr` changes.

