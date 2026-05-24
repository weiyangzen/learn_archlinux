# Research: sources/desktop/qtbase/tests/auto/tools/rcc/data/legal/rcc_legal.cpp

Source group: `group-016651-47eea74484c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/tools/rcc/data/legal/legal.qrc`

- **Purpose**: Minimal `.qrc` fixture for `rcc` tests that combines a `<legal>` block with one resource entry. It verifies that legal metadata is accepted and propagated during resource compilation.
- **Important symbols/configuration**:
  - `<!DOCTYPE RCC>` and `<RCC version="1.0">`: standard Qt resource schema.
  - `<legal>`: embeds copyright + SPDX expression (`LicenseRef-Qt-Commercial OR GPL-3.0-only`).
  - `<qresource><file>../parentdir.txt</file>`: intentionally references a parent-directory file.
- **Dependencies**: Consumed by Qt’s `rcc` tool and test harness under `qtbase/tests/auto/tools/rcc`.
- **Integration role**: Input fixture for “legal metadata + resource path” behavior; likely paired with expected generated C++ output in the next file.
- **Risks**:
  - Parent-directory path may be sensitive to test working-directory assumptions.
  - If `rcc` schema/legal handling changes, this fixture may become outdated.
- **Study notes**: The `<legal>` block is test data, not runtime logic; the meaningful runtime artifact is generated C++ resource code.

## `sources/desktop/qtbase/tests/auto/tools/rcc/data/legal/rcc_legal.cpp`

- **Purpose**: Golden/generated `rcc` output used by tests to validate legal-header emission and resource registration codegen.
- **Important symbols/configuration**:
  - File header includes legal text and generator version (`Qt 6.12.0`).
  - `qt_resource_data`, `qt_resource_name`, `qt_resource_struct`: compiled resource payload/name/tree.
  - `QT_RCC_PREPEND_NAMESPACE`, `QT_RCC_MANGLE_NAMESPACE`: namespace-safe symbol generation.
  - `qInitResources()` / `qCleanupResources()`: call `qRegisterResourceData` / `qUnregisterResourceData` with `version = 3`.
  - Static `initializer dummy;`: auto-registers resources at load and unregisters at unload.
  - Compiler conditionals: MSVC warning suppression (`4711`), Clang diagnostic push/pop.
  - `TIMESTAMP:../parentdir.txt`: placeholder token in struct blob, likely normalized by test tooling to avoid unstable mtimes.
- **Dependencies**:
  - Qt resource runtime APIs (`qRegisterResourceData`, `qUnregisterResourceData`).
  - C++ static initialization behavior and compiler-specific pragmas.
- **Integration role**: Expected artifact for regression testing `rcc` output format/content when legal metadata is present.
- **Risks**:
  - Highly brittle to `rcc` output-format changes or generator version updates.
  - Timestamp/path-dependent fields can cause nondeterministic diffs if not normalized.
  - Static initialization order can be fragile in unusual link/load scenarios (general C++ risk).
- **Study notes**: This file should be treated as generated fixture data; manual edits are intentionally non-authoritative and usually overwritten/regenerated.

