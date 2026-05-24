# Research: sources/desktop/plasma-workspace/startkde/plasma-session/plasma-autostart-list/CMakeLists.txt

Source group: `group-013156-588d4e25a7ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/startkde/plasma-session/plasma-autostart-list/CMakeLists.txt`

### Purpose
Defines a small CLI target, `plasma-autostart-list`, for inspecting Plasma autostart data.

### Important symbols/configuration
- `add_executable(plasma-autostart-list main.cpp ../autostart.cpp)`
  - Builds this tool from its own `main.cpp` plus shared `autostart.cpp` logic from parent dir.
- `target_link_libraries(plasma-autostart-list KF6::Service PlasmaAutostart)`
  - Pulls in KDE service metadata support and Plasma autostart library APIs.

### Dependencies
- Build-time: CMake, KDE Frameworks 6 target `KF6::Service`, `PlasmaAutostart`.
- Source-level coupling: explicitly reuses session autostart implementation (`../autostart.cpp`), so behavior should track runtime session logic closely.

### Integration role
Acts as a thin executable wrapper over existing autostart logic, likely for debugging/inspection during session startup development.

### Risks
- Tight relative-path source inclusion (`../autostart.cpp`) can be brittle if directory layout changes.
- No explicit compile options/definitions here; relies on broader project CMake context.

### Study notes
- Useful entrypoint when tracing how autostart items are discovered without running full session startup.
- Check parent CMake files for install rules or whether this tool is developer-only.

---

## `sources/desktop/plasma-workspace/startkde/plasma-session/plasma-autostart-list/main.cpp`

### Purpose
Implements a console utility that lists autostart entries grouped by startup phase.

### Important symbols/configuration
- `QCoreApplication app(argc, argv);`
  - Non-GUI Qt app bootstrap; suitable for CLI tool.
- `AutoStart as;`
  - Central abstraction from `../autostart.h` used to query autostart data.
- Lambda `printPhase(int phase) -> bool`
  - Clones base `AutoStart`, sets phase (`asN.setPhase(phase)`), prints entries from `asN.startList()`.
  - Output format per entry:
    - `- <name> <service>[, startAfter:<value>]`
- Hardcoded calls:
  - `printPhase(0);`
  - `printPhase(1);`
  - `printPhase(2);`

### Dependencies
- Qt Core: `QCoreApplication`, `QTextStream`, `QDebug` (included but not used in snippet).
- Local session logic: `autostart.h`/`autostart.cpp`.
- Transitive KDE/Plasma dependencies provided by CMake link targets.

### Integration role
Developer-facing inspection surface for the same autostart machinery used by Plasma session startup; helps validate ordering and `startAfter` constraints.

### Risks
- Phase range is hardcoded (0..2); if autostart phases evolve, tool output may become incomplete.
- Return value from `printPhase` is currently ignored; missed opportunity for summary/status code.
- Variable naming in lambda (`foundThings`) is semantically inverted (starts `true`, set `false` on hit, returns `!foundThings`), which can confuse maintenance.
- No argument parsing/filtering; output can be noisy in large setups.

### Study notes
- Good file for understanding observable autostart order without stepping through session startup internals.
- Next place to inspect for deeper behavior: `autostart.h/.cpp` definitions of `setPhase()` and `startList()` (especially sorting and dependency handling).

