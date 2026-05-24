# Research: sources/desktop/plasma-workspace/components/calendar/kconf_update/migrate-calendar-to-plugin-id.py.in

Source group: `group-012492-6c1f7eeabc02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/components/calendar/kconf_update/migrate-calendar-to-plugin-id.py.in`

- **Purpose**: One-time config migration script to normalize `enabledCalendarPlugins` entries in `plasma-org.kde.plasma.desktop-appletsrc` from full `.so` paths to plugin IDs (e.g. `.../holidaysevents.so` -> `holidaysevents`).
- **Key symbols / logic**:
  - `@QTPATHS_PATH@`: CMake-substituted path to `qtpaths`, used to locate the config file via `--locate-file ConfigLocation plasma-org.kde.plasma.desktop-appletsrc`.
  - `pattern = re.compile("^\\/.*\\/(.*).so$")`: captures basename before `.so`.
  - Only lines starting with `enabledCalendarPlugins=` are transformed; other lines are passed through.
- **Dependencies**:
  - Python 3 runtime.
  - `qtpaths` executable available at configured path.
  - KDE Plasma applet config file format assumptions.
- **Integration role**:
  - Intended to be invoked by KDE `kconf_update` (via `.upd` file) during Plasma config version migration.
  - Operates in-place on user config, rewriting full file content after transforming target key.
- **Risks / edge cases**:
  - `outputLines += line` on a list appends characters, not whole line; usually still writable but semantically fragile.
  - `outputPlugins += plugin` on non-matching plugin values splits into characters, causing corrupted comma-separated plugin list.
  - `appletsrcPath` may be uninitialized if no stdout lines are produced.
  - `proc.wait(3)` can raise timeout exception; not handled.
  - Regex is broad/greedy and assumes `.so` suffix only.
- **Study notes**:
  - Verify whether malformed `enabledCalendarPlugins` values can occur in real upgrades (this affects severity of `outputPlugins += plugin` bug).
  - Confirm whether this script is one-shot and idempotent across repeated runs.
  - Check generated script after CMake substitution to confirm `@QTPATHS_PATH@` correctness across distros.

### `sources/desktop/plasma-workspace/components/calendar/kconf_update/migrate-calendar-to-plugin-id.upd`

- **Purpose**: Registers a config update step for KDE’s `kconf_update`.
- **Important configuration**:
  - `Version=6`: migration applies in schema/version progression.
  - `Id=migrate-calendar-plugins`: unique update identifier.
  - `Script=migrate-calendar-to-plugin-id.py`: binds update to the Python migration script.
- **Dependencies**:
  - KDE `kconf_update` framework and script discovery/execution pipeline.
  - Matching script installed/executable in expected update script location.
- **Integration role**:
  - Declarative trigger point that makes the Python migration part of Plasma upgrade/update flow.
- **Risks**:
  - If script name/path resolution differs at install time, migration silently won’t run.
  - If `Version` sequencing conflicts with other updates, migration may be skipped or misordered.
- **Study notes**:
  - Cross-check adjacent `.upd` files for version ordering conventions in this component.
  - Verify packaging/install rules include both `.upd` and generated `.py` script.

