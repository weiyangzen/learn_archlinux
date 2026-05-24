# Research: sources/desktop/qtbase/src/plugins/CMakeLists.txt

Source group: `group-014516-6eae51f45ab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/CMakeLists.txt`

**Purpose**
- Top-level plugin build router for `qtbase/src/plugins`; conditionally includes plugin subdirectories based on available Qt targets, features, and platform.

**Important Symbols / Configuration**
- `TARGET Qt::Sql` → includes `sqldrivers`.
- `TARGET Qt::Gui` → includes `platforms`, `platforminputcontexts`, `platformthemes`.
- `QT_FEATURE_imageformatplugin AND TARGET Qt::Gui` → includes `imageformats`.
- `QT_FEATURE_library AND TARGET Qt::Gui AND NOT ANDROID` → includes `generic`.
- `TARGET Qt::Widgets` → includes `styles`.
- `TARGET Qt::PrintSupport` → includes `printsupport`.
- `TARGET Qt::Network` → includes `networkinformation`, `tls`.
- `QT_FEATURE_ctf AND TARGET Qt::Network` → includes `tracing`.

**Dependencies**
- Build-time dependency on imported Qt CMake targets (`Qt::Sql`, `Qt::Gui`, etc.).
- Feature-flag dependency on Qt configure results (`QT_FEATURE_*`).
- Platform dependency (`NOT ANDROID`) gates `generic` plugins.

**Integration Role**
- Acts as a feature/target gatekeeper so only relevant plugin families are built in a given Qt configuration.
- Encodes module coupling boundaries (e.g., network plugins only when `Qt::Network` exists).

**Risks**
- Mis-set feature flags or missing targets silently skip plugin trees (easy to miss during packaging).
- Platform-specific condition (`NOT ANDROID`) can cause behavior differences across builds.
- New plugin families require explicit insertion here; omission means they never build.

**Study Notes**
- For missing plugin outputs, first verify which `Qt::*` targets and `QT_FEATURE_*` values are present in configure logs/cache.
- Cross-check this file when comparing desktop vs mobile/embedded plugin availability.


### `sources/desktop/qtbase/src/plugins/REUSE.toml`

**Purpose**
- REUSE/SPDX metadata policy for plugin-tree non-code assets and selected config files.

**Important Symbols / Configuration**
- `version = 1` for REUSE schema.
- Annotation set 1 (`**.json`, `**.png`, `**.svg`, `**.xml`, and listed special files) assigns:
  - Copyright: `The Qt Company Ltd.`
  - License: `LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only`
- Annotation set 2 (`platforms/wasm/**`) tightens license options to:
  - `LicenseRef-Qt-Commercial OR GPL-3.0-only`
- Annotation set 3 (`**.qmake.conf`) uses:
  - `BSD-3-Clause`
- `precedence = "closest"` in each block indicates nearest matching annotation wins.

**Dependencies**
- Depends on REUSE tooling/SPDX-aware compliance checks consuming this metadata.
- Path globs depend on repository layout remaining consistent.

**Integration Role**
- Central compliance mapping for asset files where per-file headers are impractical.
- Encodes licensing exceptions (notably WASM subtree and `.qmake.conf`).

**Risks**
- Incorrect/overbroad globs may mislabel files.
- Path moves can bypass intended annotation coverage.
- Dual/multi-license expressions require careful downstream interpretation in redistribution workflows.

**Study Notes**
- When adding new asset types or plugin subtrees, update globs here to keep compliance checks green.
- Validate with REUSE tooling after structural refactors to ensure `closest` precedence still yields intended licenses.

