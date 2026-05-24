# Research: sources/desktop/gnome-shell/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-shell/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-shell/NEWS/chunk-0c82a210752e-00001-of-00002_research.md` |
| 2 | 262144-329542 | `Docs/researches/chunks/sources/desktop/gnome-shell/NEWS/chunk-0c82a210752e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0c82a210752e-00001-of-00002`

## File: `sources/desktop/gnome-shell/NEWS` (chunk `chunk-0c82a210752e-00001-of-00002`)

### Purpose
This is GNOME Shell’s historical release log (from `50.1` down to `3.5.92` in this chunk), documenting user-visible changes, bug fixes, API shifts, contributors, and translators. It is release/process metadata, not executable source.

### Important symbols / configuration surfaced in this chunk
- Version/release markers: stable (`50.1`, `49.0`), prerelease (`.alpha`, `.beta`, `.rc`).
- MR/issue references: `!NNNN` and `#NNNN` identifiers map entries to merge requests/bugs.
- Repeated platform/API flags and settings:
  - CLI/flags: `--force-animation`, `gnome-extensions` subcommands.
  - DBus/API mentions: screenshot/screencast methods, shell introspection signals, `FocusSearch`, `ShowApplications`, etc.
  - GSettings/policy-like behavior: screen lock/user-switch restrictions, high-contrast and accessibility toggles, extension validation/lockdown options.
- Recurring subsystems named in notes:
  - `quick settings`, `screen shield`, `overview`, `dash`, `app grid`, `OSK`, `extensions app`.

### Dependencies and external interfaces implied
- Core stack: Mutter/Clutter, GJS (ESM migrations), GTK/libadwaita, girepository updates.
- System services: systemd/logind, NetworkManager, IBus, PipeWire/GStreamer, UPower, Geoclue, Polkit.
- Portal/session integrations: notification portal behavior, captive portal handling, remote sessions/login manager interactions.

### Integration role in the repository
- Serves as canonical change chronology for maintainers/packagers/researchers.
- Useful for correlating behavior changes with MR IDs before inspecting code paths.
- Helps identify when architectural migrations occurred (e.g., ESM porting, quick settings redesign, gesture/input stack transitions).

### Risks / caveats
- Very high-noise source for code reasoning: entries are brief and uneven in detail.
- “Misc. bug fixes and cleanups” batches hide exact behavior changes.
- Mixed ID styles and occasional formatting/typo inconsistencies can hinder automated parsing.
- This chunk is partial (`...00001-of-00002`), so timeline/context is incomplete by itself.

### Study notes
- Strong long-term themes: accessibility, input methods/OSK, lock/login robustness, notifications, quick settings evolution, extension API compatibility.
- For deeper research, use MR IDs from this file as entry points, then inspect corresponding commits/files to confirm exact code-level impact.
- If building a timeline, normalize release tags and classify entries by subsystem (UI shell, auth/lock, network, extensions, a11y, perf/crash/leak).

### Chunk 2: `chunk-0c82a210752e-00002-of-00002`

### `sources/desktop/gnome-shell/NEWS` (chunk `0c82a210752e-00002-of-00002`)

**Purpose**
- This chunk is a historical upstream changelog for GNOME Shell releases roughly from `3.5.91` back to `3.0.0.1`.
- It documents feature additions, UX/design iterations, API/ABI changes, bug fixes, and translation contributor updates.
- It is a **reference artifact**, not executable config/code.

**Important symbols and configuration surfaced**
- GSettings keys and modes mentioned: `org.gnome.shell.overrides.dynamic-workspaces`, `org.gnome.shell.enabled-extensions`, `workspaces-only-on-primary`, `disable-save-to-disk`, `developer-tools`, and initial/login/GDM modes.
- Extension/platform APIs: `ExtensionUtils.getCurrentExtension()`, extension enable/disable/update flow, browser plugin integration, `Main.panel.addToStatusArea`.
- UI/toolkit symbols and breakage points: removal of `StIconType`, removal of `StContainer`/`StGroup`, `StWidget` becoming concrete, CSS support additions (`background-size`, `background-repeat`, themable fade/offset).
- D-Bus interfaces/methods: screenshot APIs (`Screenshot`, `ScreenshotWindow`, `FlashArea`, `include_cursor`), `Eval()` gating, mount operation handling (`org.Gtk.MountOperationHandler`).

**Dependencies and ecosystem touchpoints**
- Strong coupling with GNOME stack components: Mutter/Clutter/Cogl, GJS, GTK, GDM, NetworkManager, Telepathy, IBus, GStreamer 1.0, AccountsService, Caribou, Evolution Data Server, systemd, GNOME Keyring.
- Multiple entries are explicit compatibility ports for upstream API deprecations/changes, indicating frequent cross-project churn in this era.

**Integration role in repository research**
- Useful as a timeline to map when behavior changed (lock screen, overview, message tray, search providers, extension lifecycle, network dialogs).
- Helps explain downstream patching/packaging decisions and extension compatibility issues across versions.
- Provides issue IDs for tracing regressions to upstream bug history.

**Risks / caveats**
- Changelog is selective and human-written; omissions and phrasing ambiguity are possible.
- Contains typo/noise artifacts (e.g., stray characters, inconsistent contributor spellings), so it should not be treated as canonical API spec.
- Version-scoped changes can be misapplied if exact target release isn’t matched.

**Study notes**
- High-value themes: extension system evolution, D-Bus/GDBus migration, lock/login screen architecture, notification/message tray redesign, and network stack integration changes.
- For source archaeology, pair this file with corresponding tagged code and commit history before concluding behavior in a given release.
