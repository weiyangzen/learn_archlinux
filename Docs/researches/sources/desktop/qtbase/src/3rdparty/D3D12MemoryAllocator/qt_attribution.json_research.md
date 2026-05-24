# Research: sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/qt_attribution.json

Source group: `group-013881-6e6ba62c62f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/D3D12MemAlloc.h`

**Purpose**
- Public API header for AMD’s D3D12 Memory Allocator (D3D12MA), plus extensive embedded usage/docs.
- Defines allocator/pool/allocation/defragmentation/virtual-allocation interfaces used to manage D3D12 heap placement and budgeting.

**Important symbols/configuration**
- Compile-time config macros:
  - `D3D12MA_D3D12_HEADERS_ALREADY_INCLUDED`
  - `D3D12MA_DXGI_1_4`
  - `D3D12MA_USE_SMALL_RESOURCE_PLACEMENT_ALIGNMENT`
  - `D3D12MA_ATOMIC_UINT32`, `D3D12MA_ATOMIC_UINT64`
  - `D3D12MA_EXPORTS` / `D3D12MA_IMPORTS` (`D3D12MA_API`)
- Core types/classes:
  - `ALLOCATOR_DESC`, `Allocator`, `CreateAllocator`
  - `ALLOCATION_DESC`, `ALLOCATION_FLAGS`, `Allocation`
  - `POOL_DESC`, `POOL_FLAGS`, `Pool`
  - `DEFRAGMENTATION_*`, `DefragmentationContext`
  - `VIRTUAL_BLOCK_DESC`, `VIRTUAL_ALLOCATION_DESC`, `VirtualBlock`, `CreateVirtualBlock`
  - Stats structs: `Statistics`, `DetailedStatistics`, `TotalStatistics`, `Budget`
- COM-style lifetime via `IUnknownImpl` (`AddRef/Release/QueryInterface`).
- Flag operators enabled via `DEFINE_ENUM_FLAG_OPERATORS(...)`.

**Dependencies**
- Direct dependencies on D3D12/DXGI headers (`d3d12.h`, `dxgi1_4.h`) unless overridden.
- Uses COM interfaces (`ID3D12Device*`, `IDXGIAdapter*`, `ID3D12Resource*`, etc.).
- Requires C++ standard library atomics unless custom atomics provided.

**Integration role**
- Third-party backend allocator for Qt’s D3D12 path (aligned with attribution: memory management for QRhi D3D12 backend).
- Serves as stable API surface; implementation is expected in paired `D3D12MemAlloc.cpp`.

**Risks / attention points**
- Correct resource lifetime ordering is critical (resource vs allocation release semantics differ by call form).
- Defragmentation is cooperative and easy to misuse (must recreate/copy/sync resources before `EndPass`).
- Threading behavior depends on `ALLOCATOR_FLAG_SINGLETHREADED`; `VirtualBlock` is explicitly not thread-safe.
- Many features are interface-gated (`ID3D12Device8/10`, `ID3D12Device1`, DXGI 1.4); behavior degrades/returns `E_NOINTERFACE` when unavailable.
- Header docs mention some “undefined behavior” cases (e.g., linear pool modes requiring `MaxBlockCount == 1`).

**Study notes**
- Treat as both API contract and authoritative usage guide.
- For runtime behavior details and debug macros (“Configuration Begin/End”), cross-read `D3D12MemAlloc.cpp`.
- Validate any local patches against upstream GPUOpen tag/commit to avoid ABI/API drift.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/LICENSE.txt`

**Purpose**
- Canonical license text for bundled D3D12MA.

**Important symbols/configuration**
- Standard MIT License grant and warranty disclaimer.

**Dependencies**
- None (legal metadata file).

**Integration role**
- Satisfies redistribution obligations for third-party code in Qt tree.

**Risks / attention points**
- Packaging/distribution must retain this notice in copies/substantial portions.

**Study notes**
- Matches header banner and attribution metadata; no custom clauses.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/REUSE.toml`

**Purpose**
- REUSE compliance manifest declaring SPDX copyright/license for files.

**Important symbols/configuration**
- `version = 1`
- Global annotation over `["**"]` with:
  - `SPDX-FileCopyrightText`
  - `SPDX-License-Identifier = "MIT"`
- `precedence = "closest"` indicates nearest annotation wins if overridden later.

**Dependencies**
- REUSE tooling expectations (SPDX-based scanners/CI checks).

**Integration role**
- Enables machine-readable license scanning in repository compliance workflows.

**Risks / attention points**
- Broad wildcard may need overrides if non-MIT files are later added under this subtree.

**Study notes**
- Consistent with `LICENSE.txt` and `qt_attribution.json`.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/D3D12MemoryAllocator/qt_attribution.json`

**Purpose**
- Qt third-party attribution record used by Qt’s licensing/compliance system.

**Important symbols/configuration**
- Identity fields: `Id`, `Name`, `Homepage`
- Qt linkage: `QDocModule: "qtgui"`, `QtUsage: "Memory management for the D3D12 backend of QRhi."`
- Version pin: git commit SHA in `Version`
- License linkage: `License`, `LicenseId`, `LicenseFile`, `Copyright`

**Dependencies**
- Consumed by Qt’s attribution/reporting pipeline and docs tooling.

**Integration role**
- Connects vendored source to Qt module usage and legal metadata for releases.

**Risks / attention points**
- `Version` is commit hash (not semver); updates require synchronized source + attribution update.
- `PURL` contains `$<VERSION>` placeholder pattern; downstream tooling must substitute correctly.

**Study notes**
- Confirms intended runtime scope: QRhi D3D12 backend memory management only, not a general Qt-wide allocator.

