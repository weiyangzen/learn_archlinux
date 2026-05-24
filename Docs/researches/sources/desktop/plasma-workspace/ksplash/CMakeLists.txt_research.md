# Research: sources/desktop/plasma-workspace/ksplash/CMakeLists.txt

Source group: `group-012638-04bab7ba696c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/ksplash/CMakeLists.txt`
**Purpose**
- Defines the build scope for `ksplash` by including only one child directory: `ksplashqml`.

**Important symbols/configuration**
- `add_subdirectory(ksplashqml)`: the sole CMake directive here; delegates all actual target definitions to that subdir.

**Dependencies**
- Build dependency is structural: this directory depends on a valid `ksplashqml/CMakeLists.txt`.
- No direct libraries, options, or feature flags are declared in this file.

**Integration role**
- Acts as a thin routing node in the Plasma Workspace build graph, making `ksplashqml` the active splash implementation path from this level.

**Risks**
- If legacy splash implementations are expected, this file does not include them.
- Any `ksplash`-level configuration must be handled elsewhere; this file provides no guardrails/options.

**Study notes**
- For behavior/build details, the next required source is `ksplash/ksplashqml/*` (this file itself is intentionally minimal).

---

### `sources/desktop/plasma-workspace/ksplash/README`
**Purpose**
- Documents historical KDE splash architecture, theme metadata format, and startup state signaling semantics shared across splash implementations.

**Important symbols/configuration**
- Theme location (as documented): `$KDEDIRS/share/apps/ksplash/Themes/<theme>/`.
- Required/expected files per theme:
  - Required: `Theme.rc`
  - Recommended: `Preview.png`
- `Theme.rc` schema:
  - Group: `[KSplash Theme: <theme name>]`
  - Keys: `Name`, `Description`, `Version`, `Author`, `Engine`
  - `Engine` values listed: `None`, `Simple`, `KSplashX`
- Startup states enumerated:
  - `initial`, `kded`, `confupdate`, `kcminit`, `ksmserver`, `wm`, `desktop`, `ready`
- Explicit caveat: state order/availability/timing are unstable and should not be treated as strict lifecycle guarantees.

**Dependencies**
- Conceptual dependencies on:
  - A configuration module (`kcm`) reading/displaying theme metadata.
  - Session startup code deciding implementation/engine and advancing splash states.

**Integration role**
- Serves as contract-level documentation between theme authors, config UI, and startup/splash runtime.
- Provides compatibility expectations for metadata and progress signaling, while warning against hard-coding strict state assumptions.

**Risks**
- Likely mixed historical/current content: references to `none`, `simple`, `ksplashx`, and KDE3-era notes may not match current build composition.
- Theme path and engine names may be legacy in modern Plasma contexts; verify against active code before relying on this README as authoritative.
- Startup-state consumers that assume strict sequencing are fragile by design per README’s own warning.

**Study notes**
- Treat this file as historical/interface guidance, not definitive runtime truth.
- Cross-check actual engine handling and state emission in current `ksplashqml` and startup/session code before drawing conclusions.

