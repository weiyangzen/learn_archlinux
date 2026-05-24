# Research: sources/desktop/qtbase/examples/corelib/serialization/savegame/CMakeLists.txt

Source group: `group-013475-fdda19bde351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/CMakeLists.txt`
- **Purpose:** Defines Qt6/CMake build for the `savegame` console example.
- **Important symbols/config:** `project(savegame LANGUAGES CXX)`, `find_package(Qt6 REQUIRED COMPONENTS Core)`, `qt_add_executable(...)`, `target_link_libraries(... Qt6::Core)`, install destinations via `CMAKE_INSTALL_BINDIR/LIBDIR`, deploy helper via `qt_generate_deploy_app_script`.
- **Dependencies:** CMake >= 3.16, Qt6 Core module, Qt deploy macros.
- **Integration role:** Build-system entrypoint for modern Qt6 builds; wires all source/header units into one executable.
- **Risks/constraints:** Hard-fails on Android (`message(FATAL_ERROR ...)`), so this example is desktop-only; deployment behavior depends on platform support and Qt deploy script generation.
- **Study notes:** Compare with `savegame.pro` for legacy qmake vs CMake migration patterns in Qt examples.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/character.cpp`
- **Purpose:** Implements `Character` data model behavior, JSON conversion, and text rendering.
- **Important symbols/config:** `Character::fromJson`, `Character::toJson`, `Character::print`; enum-to-string via `QMetaEnum::fromType<ClassType>().valueToKey(...)`.
- **Dependencies:** `character.h`, `QJsonObject/QJsonValue`, `QMetaEnum`, `QTextStream`.
- **Integration role:** Leaf serializer used by both `Level` and `Game`; establishes object-level schema keys (`name`, `level`, `classType`).
- **Risks/constraints:** Minimal validation (accepts any numeric `classType`); missing/mistyped fields silently fall back to defaults.
- **Study notes:** Good reference for defensive field extraction (`if (const QJsonValue v = ...; v.isX())`) and Qt gadget enum reflection.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/character.h`
- **Purpose:** Declares plain value-type `Character` with enum metadata and serialization APIs.
- **Important symbols/config:** `Q_GADGET`, `enum ClassType { Warrior, Mage, Archer }`, `Q_ENUM(ClassType)`, `fromJson/toJson`, `print`.
- **Dependencies:** Qt Core types (`QString`, `QJsonObject`) and meta-object system macros.
- **Integration role:** Shared domain type consumed by `Level` and `Game`.
- **Risks/constraints:** Not a `QObject`; no signals/slots/lifetime management, only static metadata.
- **Study notes:** `Q_GADGET + Q_ENUM` shows lightweight enum introspection without QObject inheritance.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/game.cpp`
- **Purpose:** Implements top-level game state lifecycle: new game generation, load/save in JSON or CBOR, and structured printout.
- **Important symbols/config:** `Game::SaveFormat`, `newGame`, `loadGame`, `saveGame`, `read`, `toJson`; file names switch by format (`save.json` / `save.dat`); CBOR bridge via `QCborValue::fromCbor(...).toMap().toJsonObject()` and `QCborValue::fromJsonValue(...).toCbor()`.
- **Dependencies:** `game.h`, `Character`, `Level`, Qt JSON/CBOR APIs, `QFile`, `QRandomGenerator`, `QTextStream`.
- **Integration role:** Central orchestrator that composes nested serializers and persistence I/O.
- **Risks/constraints:** No parse-error checks on JSON/CBOR decode; assumes decoded structure validity; fixed save filenames in CWD can overwrite prior runs.
- **Study notes:** Demonstrates format-agnostic internal model (`QJsonObject` as canonical intermediate) with dual persistence backends.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/game.h`
- **Purpose:** Declares aggregate `Game` model and persistence interface.
- **Important symbols/config:** `enum SaveFormat { Json, Binary }`, getters (`player`, `levels`), mutating operations (`newGame`, `loadGame`, `saveGame`), serialization helpers (`read`, `toJson`).
- **Dependencies:** `character.h`, `level.h`, `QList`, `QJsonObject`.
- **Integration role:** Public API boundary used by `main.cpp`; hides storage fields `mPlayer/mLevels`.
- **Risks/constraints:** Getter methods return by value (copies); fine for example scale but not optimized for large data.
- **Study notes:** Clean example of separating external persistence methods from internal JSON mapping helpers.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/level.cpp`
- **Purpose:** Implements `Level` model serialization/deserialization and text output.
- **Important symbols/config:** `Level::fromJson`, `Level::toJson`, `setNpcs`, `print`; schema keys `name` and `npcs`.
- **Dependencies:** `level.h`, `Character::fromJson/toJson`, `QJsonArray`, `QTextStream`.
- **Integration role:** Mid-level container between `Game` and `Character` in nested object graph.
- **Risks/constraints:** Array elements are assumed object-like; non-object JSON values become default `Character` entries if passed through `toObject()`.
- **Study notes:** Shows list preallocation (`reserve`) and iterative conversion of nested arrays.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/level.h`
- **Purpose:** Declares `Level` value type with NPC list and JSON API.
- **Important symbols/config:** constructors (`Level()`, `explicit Level(const QString&)`), `npcs`/`setNpcs`, `fromJson/toJson`, `print`.
- **Dependencies:** `character.h`, Qt containers/types (`QList`, `QJsonObject`, `QString` via include chain).
- **Integration role:** Reusable unit for `Game::mLevels`.
- **Risks/constraints:** Mutable full-list setter replaces all NPCs; no incremental update API.
- **Study notes:** Straightforward container model useful for learning nested serialization composition.

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/main.cpp`
- **Purpose:** CLI entrypoint controlling new/load flow, output, and save.
- **Important symbols/config:** argument parsing with `QCoreApplication::arguments()`, mode flags:
  - `newGame`: default true unless first arg is `"load"`.
  - `json`: default true unless second arg is `"binary"`.
  - format dispatch: `Game::Json` vs `Game::Binary`.
- **Dependencies:** `game.h`, `QCoreApplication`, `QStringList`, `QTextStream`, `_L1` string literal namespace.
- **Integration role:** Runtime composition layer that invokes `Game` APIs and returns process status codes.
- **Risks/constraints:** Very permissive CLI contract (positional only, no help/validation); load failures terminate with `1`.
- **Study notes:** Good minimal pattern for Qt Core-only command-line app (no GUI module).

## `sources/desktop/qtbase/examples/corelib/serialization/savegame/savegame.pro`
- **Purpose:** Legacy qmake project definition for the same example.
- **Important symbols/config:** `QT += core`, `QT -= gui`, `CONFIG += cmdline`, `TEMPLATE = app`, source/header lists, install path under `QT_INSTALL_EXAMPLES`.
- **Dependencies:** qmake toolchain and Qt Core module.
- **Integration role:** Alternate build entrypoint alongside CMake for compatibility/teaching.
- **Risks/constraints:** Duplicates file lists with CMake file, so drift is possible if one build definition changes.
- **Study notes:** Useful for understanding Qt’s transition period where examples ship both `.pro` and `CMakeLists.txt`.

