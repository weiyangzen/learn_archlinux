# Research: sources/input/fcitx5/test/addon2/fcitx5/addon/dummyaddon3.conf

Source group: `group-022642-755fe54e17e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/test/addon2/fcitx5/addon/dummyaddon.conf`

- **Purpose**: Baseline addon descriptor for a minimal module (`dummyaddon`) used by tests.
- **Important symbols/configuration**:
  - `[Addon]` section defines core metadata.
  - `Name=dummyaddon`
  - `Type=SharedLibrary`
  - `Library=libdummyaddon`
  - `Category=Module`
  - `Version=1.0.0`
- **Dependencies**: None declared in this file.
- **Integration role**: Likely acts as a dependency target for other test addons that reference `dummyaddon` with version constraints.
- **Risks/edge cases**:
  - Library naming assumes `libdummyaddon` is discoverable by loader/runtime.
  - Version is pinned here (`1.0.0`), so tests depending on higher/lower required versions can intentionally fail/pass.
- **Study notes**:
  - Good reference for required minimum addon metadata shape.
  - Compare against other files to understand dependency resolution behavior.

---

### `sources/input/fcitx5/test/addon2/fcitx5/addon/dummyaddon2.conf`

- **Purpose**: Test addon with both hard and optional dependency declarations, plus multiple library entries.
- **Important symbols/configuration**:
  - `[Addon]`: `Name=dummyaddon2`, `Type=SharedLibrary`, `Category=Module`
  - `Library=libdummyaddondeps;libdummyaddon` (semicolon-separated libraries)
  - `[Addon/Dependencies]`: `0=dummyaddon:0.1.0` (required dependency)
  - `[Addon/OptionalDependencies]`: `0=dummyaddon:2.1.1` (optional dependency)
- **Dependencies**:
  - Required: `dummyaddon` at version `0.1.0`.
  - Optional: `dummyaddon` at version `2.1.1`.
- **Integration role**:
  - Exercises parser/loader logic for:
    - required vs optional dependency handling,
    - version comparison semantics,
    - multi-library field parsing.
- **Risks/edge cases**:
  - Same addon appears in both required and optional sets with different version requirements; conflict/precedence behavior is test-relevant.
  - Missing explicit `Version` for `dummyaddon2` may rely on default behavior.
- **Study notes**:
  - This file is useful to validate whether optional unsatisfied constraints are tolerated while required ones gate loadability.
  - Check how dependency indices (`0=...`) are interpreted (ordered map/list semantics).

---

### `sources/input/fcitx5/test/addon2/fcitx5/addon/dummyaddon3.conf`

- **Purpose**: Test addon with a stricter required dependency version.
- **Important symbols/configuration**:
  - `[Addon]`: `Name=dummyaddon3`, `Type=SharedLibrary`, `Library=libdummyaddon`, `Category=Module`
  - `[Addon/Dependencies]`: `0=dummyaddon:2.0.0`
- **Dependencies**:
  - Required: `dummyaddon` at version `2.0.0`.
- **Integration role**:
  - Likely used to test dependency failure paths when available `dummyaddon` version is lower (e.g., `1.0.0` from `dummyaddon.conf`).
- **Risks/edge cases**:
  - Reuses `libdummyaddon` library name despite different addon name (`dummyaddon3`), potentially testing metadata-vs-binary decoupling.
  - No explicit addon `Version` field here either; behavior may depend on framework defaults.
- **Study notes**:
  - Compare outcomes against `dummyaddon2.conf` to isolate required-version enforcement behavior.
  - Useful fixture for negative dependency resolution tests.

