# Research: sources/gaming/wine/programs/wusa/Makefile.in

Source group: `group-020473-0f1e106b10ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/wusa/Makefile.in`

**Purpose**
- Declares build recipe for Wine’s `wusa.exe` program (Windows Update Standalone Installer emulation).

**Important symbols/configuration**
- `MODULE = wusa.exe`
- `IMPORTS = cabinet shlwapi ole32 oleaut32 advapi32 shell32`
- `EXTRADLLFLAGS = -mwindows -municode` (GUI subsystem + Unicode entry path)
- `SOURCES = main.c manifest.c`

**Dependencies**
- Links against CAB extraction (`cabinet`) plus shell/COM/registry related Win32 libs.

**Integration role**
- Ties runtime installer logic (`main.c`) with XML manifest/update parsing (`manifest.c`) into one executable.

**Risks**
- Missing/incorrect import list would break runtime features (FDI, COM XML, registry/file APIs).

**Study notes**
- This file is the high-level map of module composition; use it first to identify runtime surfaces and linked subsystems.

---

## `sources/gaming/wine/programs/wusa/main.c`

**Purpose**
- Implements end-to-end `.msu` installation workflow:
  1. Extract MSU/CAB payloads to temp dirs
  2. Parse manifests/updates
  3. Resolve dependency graph
  4. Dry-run validation
  5. File copy + registry writes
  6. Cleanup temp artifacts

**Important symbols/configuration**
- State:
  - `struct installer_state` (`norestart`, `quiet`, `tempdirs`, `assemblies`, `updates`)
- CAB/FDI bridge:
  - `cabinet_*` callbacks (`open/read/write/seek/...`)
  - `extract_cabinet()`, `cabinet_notify()`
- Parsing/install pipeline:
  - `load_assemblies_from_cab()`
  - `install_msu()`, `install_updates()`, `install_assembly()`
- File install:
  - `install_files()`, `install_files_copy()`
  - expression resolution: `expand_expression()`, `lookup_expression()`
- Registry install:
  - `install_registry()`, `install_registry_value()`
  - parsers: `parse_multisz()`, `parse_hex()`, `split_registry_key()`
- WOW64 behavior:
  - `restart_as_x86_64()` relaunches system `wusa.exe` when running under WOW64.
- Entry point:
  - `wmain()` parses `/norestart`, `/quiet`, and input filename.

**Dependencies**
- Win32 APIs: file I/O, process creation, registry, temp paths, WOW64, shell CSIDL resolution.
- FDI (`fdi.h`) for CAB extraction.
- Wine list/debug helpers (`wine/list.h`, `wine/debug.h`).
- Parser API from `wusa.h`/`manifest.c` (`load_manifest`, `load_update`, free helpers).

**Integration role**
- Orchestrator layer: consumes parsed assembly/update structures and performs actual installation side effects.

**Risks**
- No transactional rollback: partial install possible if failure occurs after some file/registry operations.
- CAB support gaps explicitly noted (`fdintPARTIAL_FILE`, `fdintNEXT_CABINET`, msdelta warning).
- Dry-run checks mainly file existence/parse viability, not full write-permission safety.
- Path expression handling is limited to known keys; unknown keys fail install path expansion.
- Uses mutable registry key strings via `split_registry_key()`; callers must pass owned writable buffers (currently true from parser allocations).
- COM init uses `CoInitialize(NULL)` without matching `CoUninitialize()` in this unit.

**Study notes**
- Read `install_msu()` first for control flow, then `install_assembly()` for dependency recursion semantics.
- `ASSEMBLY_STATUS_IN_PROGRESS` is the cycle guard.
- Architecture handling is split across WOW64 relaunch and per-assembly arch checks.

---

## `sources/gaming/wine/programs/wusa/manifest.c`

**Purpose**
- Parses XML manifest/update metadata into internal linked-list models used by installer execution.

**Important symbols/configuration**
- Alloc/free lifecycle:
  - `alloc_*` and `free_*` for dependency/fileop/registryop/assembly structures
  - `clear_identity()`, `free_assembly()`, `free_dependency()`
- XML helpers (MSXML COM DOM):
  - `load_xml()`, `get_xml_attribute()`, `check_xml_tagname()`, `select_xml_node()`
  - generic iterator: `call_xml_callbacks()`
- Manifest parsing entry:
  - `load_manifest()` expects root `<assembly>`
- Update parsing entry:
  - `load_update()` expects root `<unattend>`
- Hierarchical readers:
  - assembly/dependency/package/component/file/registry/unattend/servicing/package callbacks.

**Dependencies**
- COM + MSXML (`CoCreateInstance` for `CLSID_DOMDocument`, `IXMLDOM*` interfaces).
- Wine list/debug primitives and shared structs from `wusa.h`.

**Integration role**
- Data ingestion layer: transforms XML into `assembly_entry` and update dependency lists consumed by `main.c`.

**Risks**
- Behavior is mixed strict/lenient:
  - Some unexpected tags return `FALSE` (abort branch), others are ignored with `FIXME`.
- Many required attributes are hard-fail (`read_identity`, file/registry required fields), so schema drift can break install.
- COM object/variant handling is mostly careful, but parser relies on specific XML layouts and tag names.

**Study notes**
- `call_xml_callbacks()` is the common traversal pattern; most parsing logic is callback-dispatch around tag names.
- Dependency sources are both `<dependency>` and package/component identities, which can affect graph breadth.

---

## `sources/gaming/wine/programs/wusa/wusa.h`

**Purpose**
- Shared data model + utility helpers for installer/parser modules.

**Important symbols/configuration**
- Assembly status enum:
  - `ASSEMBLY_STATUS_NONE`, `IN_PROGRESS`, `INSTALLED`
- Core structs:
  - `assembly_identity`
  - `dependency_entry`, `fileop_entry`, `registrykv_entry`, `registryop_entry`, `assembly_entry`
- Cross-module API:
  - `free_assembly()`, `free_dependency()`
  - `load_manifest()`, `load_update()`
- Encoding/path helpers:
  - `strdupWtoA()`, `strdupAtoW()`, `strdupWn()`

**Dependencies**
- Relies on Wine’s intrusive list type (`struct list`) and Windows character types.

**Integration role**
- Contract boundary between parser (`manifest.c`) and installer executor (`main.c`).

**Risks**
- Inline conversion helpers use `CP_ACP`; non-ACP-safe filenames/strings may be lossy.
- Ownership is manual for all allocated string/list fields; misuse can leak or double-free.

**Study notes**
- Treat this as the canonical schema for what manifest parsing must populate and installer logic must consume.

