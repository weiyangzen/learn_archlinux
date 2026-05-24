# Research: sources/desktop/plasma-workspace/startkde/plasmaautostart/plasmaautostart.cpp

Source group: `group-013158-9d1c5a865050`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/startkde/plasmaautostart/CMakeLists.txt`
**Purpose**
- Builds `PlasmaAutostart` as a static library from `plasmaautostart.cpp` for reuse inside `startkde`/session startup code.

**Important symbols/configuration**
- `add_library(PlasmaAutostart STATIC ...)`: no shared ABI boundary; linked into consumers.
- `POSITION_INDEPENDENT_CODE ON`: enables PIC even for static archive, useful when later linked into shared objects.
- `target_link_libraries(... KF6::CoreAddons KF6::ConfigCore)`: declares KDE Framework runtime/config dependencies.

**Dependencies**
- KDE Frameworks 6 targets: CoreAddons + ConfigCore.
- Implicit Qt/KF deps are pulled transitively by those targets.

**Integration role**
- Provides autostart decision/manipulation logic as an internal utility library for Plasma startup pipeline.

**Risks**
- Static linkage can duplicate code across binaries if many targets consume it.
- PIC on static code is correct for flexibility, but slightly increases compile/link cost.

**Study notes**
- Confirm which final executables link this target to understand startup-path impact and ownership.


## FILE: `sources/desktop/plasma-workspace/startkde/plasmaautostart/plasmaautostart.cpp`
**Purpose**
- Implements `.desktop` autostart entry inspection and mutation (enable/disable autostart, command, phase, environment filters, condition checks).

**Important symbols/configuration**
- `PlasmaAutostart::copyIfNeeded()`: copies global autostart file into user config before mutation (overlay model).
- Constructor path resolution:
  - absolute `entryName` uses direct file path.
  - relative/empty name resolves under `GenericConfigLocation/autostart/`.
- `setAutostarts(bool)`: toggles `Hidden` key (XDG semantics).
- `autostarts(environment, checkFlags)`: combines existence, `Hidden`, environment filter, `tryExec`, and KDE condition checks.
- `isStartConditionMet(QStringView)`: parses `rcfile:group:entry:default` and reads `KConfig`.
- `readEntry(...)` helper maps `X-KDE-autostart-phase` from numeric/string aliases to enum.
- `allowedEnvironments()` / `excludedEnvironments()`: `OnlyShowIn` / `NotShowIn`.
- `startAfter()`: reads `X-KDE-autostart-after`.

**Dependencies**
- Qt: `QCoreApplication`, `QDir`, `QFile`, `QStandardPaths`, `QStringView`.
- KDE: `KDesktopFile`, `KConfig`, `KConfigGroup`.
- MOC integration via `#include "moc_plasmaautostart.cpp"`.

**Integration role**
- Encapsulates startup policy evaluation used by Plasma session startup to decide whether/how an autostart entry should run.

**Risks**
- `copyIfNeededChecked` appears uninitialized on constructor path where `path` is non-empty; `copyIfNeeded()` reads it before guaranteed assignment (possible UB / nondeterministic behavior).
- `isServiceRegistered()` blindly appends `.desktop`; caller passing a full filename could yield `name.desktop.desktop`.
- Condition parser is permissive: malformed conditions default to `true`, potentially enabling unexpected starts.
- Environment matching is exact string containment; case/alias mismatches may cause surprising results.

**Study notes**
- Verify header/constructor initialization strategy in current branch history for `copyIfNeededChecked`.
- Check who passes `entryName` to `isServiceRegistered()` and whether suffix normalization is enforced upstream.
- Trace callers of `autostarts(..., CheckAll)` to confirm intended strictness in real session startup.


## FILE: `sources/desktop/plasma-workspace/startkde/plasmaautostart/plasmaautostart.h`
**Purpose**
- Public class contract for autostart entry management, imported from KService and adapted for Plasma workspace.

**Important symbols/configuration**
- `Condition` flags + `Q_DECLARE_FLAGS(Conditions, Condition)`: bitmask control over validation depth.
- `StartPhase` enum: `BaseDesktop`, `DesktopServices`, `Applications`.
- Core API surface:
  - Mutation: `setAutostarts`, `setCommand`.
  - Queries: `autostarts`, `command`, `startPhase`, environment lists, `startAfter`.
  - Static helpers: `isServiceRegistered`, `isStartConditionMet`.
- Private state:
  - `QString name`
  - `KDesktopFile *df`
  - `bool copyIfNeededChecked`

**Dependencies**
- Qt object model (`QObject`, `Q_OBJECT`, `QStringList`).
- Forward-declared KDE type `KDesktopFile`.

**Integration role**
- Defines a focused abstraction around desktop autostart metadata so startup code can remain policy-driven instead of parsing raw `.desktop` files directly.

**Risks**
- Raw pointer ownership (`KDesktopFile *df`) and manual lifecycle make correctness sensitive to constructor/destructor paths.
- `bool copyIfNeededChecked` lacks in-class initializer in header; correctness depends on constructor fully initializing it.
- API docs mention `setExec` in comments, but implementation exposes `setCommand`; possible stale documentation mismatch.

**Study notes**
- Consider modernizing to RAII (`std::unique_ptr<KDesktopFile>`) and explicit member initialization for robustness.
- Audit doc comments against actual API names to reduce maintenance drift.

