# Research: sources/gaming/wine/dlls/msi/tests/install.c

Source group: `group-019107-7d9ccefea12c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/tests/install.c`

**Purpose**
- Large Wine conformance test suite for MSI install behavior (`MsiInstallProductA` and related APIs).
- Builds synthetic MSI databases and CABs in-process, then validates install/uninstall outcomes across files, registry, features, media layouts, transforms, custom actions, platform/language validation, WOW64 behavior, and reboot-pending flows.

**Important symbols / configuration**
- Global environment flags and paths: `is_wow64`, `is_64bit`, `CURR_DIR`, `PROG_FILES_DIR`, `COMMON_FILES_DIR`, `WINDOWS_DIR`, `system_dir`, `syswow_dir`.
- Massive inline MSI table fixtures (`*_dat`) representing IDT table content for many scenarios.
- Table-set selectors (`msi_table ..._tables[]`) are scenario presets used by tests.
- Core fixture builders:
  - `create_database*()` / `write_msi_summary_info()` for MSI authoring.
  - `create_cab_file()` plus FCI callbacks (`fci_open/read/write/...`) for cabinet generation.
  - `add_custom_dll()` / `load_resource()` for Binary table custom action payload.
- Execution harness: `START_TEST(install)` sets temp cwd, logging, elevation, then runs all `test_*` functions.

**Dependencies**
- Windows Installer APIs: `msi.h`, `msiquery.h`, summary info, views/queries, actions.
- Cabinet/FCI APIs: `fci.h` and callback contract.
- Win32 platform APIs: file I/O, registry, services/token elevation, shell operations, WOW64 redirection, COM storage (`IStorage`/`IStream`) for transform/property streams.
- Wine test framework: `wine/test.h`, `utils.h` (`ok`, `skip`, `todo_wine`, helpers like `create_file`, restart elevation).

**Integration role**
- Acts as a high-coverage behavioral spec for Wine’s `msi.dll`.
- Exercises engine behavior across sequence ordering, condition evaluation, component states, media resolution, admin image/admin install, shared components, upgrade code handling, source resolution timing, and mixed 32/64-bit registry/component semantics.
- Serves as regression net for Wine-vs-Windows deltas (`todo_wine` markers capture known mismatches).

**Risks / fragility**
- Privilege-sensitive: many tests require elevation and write to protected locations/keys.
- Heavy global side effects: `Program Files`, `C:\Windows`, HKLM/HKCU, pending rename operations.
- Cleanup-path fragility: failures can leave residual files/keys and influence later tests.
- Platform- and locale-dependent branches (WOW64, 32/64-bit, `LANG_ENGLISH_US`) can produce divergent outcomes.
- Some expectations are explicitly unstable or incomplete (`todo_wine`, `if (0)` crash guards).

**Study notes**
- Best reading order: helper infrastructure (`create_database*`, CAB callbacks) -> table-set presets (`*_tables`) -> `test_*` families -> `START_TEST`.
- Prefix mapping is useful: e.g., `cc_*` continuous cabs, `fo_*` feature override, `pv_*` package validation, `shc_*` shared component, `ft_*` feature tree, `sr_*` source resolution.
- `spmap` is a combinatorial source-path truth table; treat it as generated-like test matrix logic rather than hand-authored narrative logic.

