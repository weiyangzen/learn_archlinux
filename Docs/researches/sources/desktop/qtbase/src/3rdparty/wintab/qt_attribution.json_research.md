# Research: sources/desktop/qtbase/src/3rdparty/wintab/qt_attribution.json

Source group: `group-014081-54757ac3061b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/wintab/REUSE.toml`

**Purpose**
- Declares SPDX/REUSE metadata for the vendored `wintab` subtree so license scanners can attribute files consistently.

**Important symbols/configuration**
- `version = 1`: REUSE spec format version.
- Single `[[annotations]]` with:
  - `path = ["**"]`: applies to all files in this subtree.
  - `precedence = "closest"`: nearest annotation wins if overrides exist deeper.
  - `SPDX-FileCopyrightText`: `Copyright 1991-1998 by LCS/Telegraphics.`
  - `SPDX-License-Identifier`: `LicenseRef-Lcs-Telegraphics`.

**Dependencies**
- Consumed by REUSE/SPDX tooling in compliance pipelines, not runtime code.

**Integration role**
- Provides legal metadata backing Qt’s third-party attribution for Wintab headers.

**Risks**
- Custom license ID (`LicenseRef-*`) requires matching license text elsewhere in project policy/docs; mismatch can break automated compliance checks.

**Study notes**
- Treat as compliance control plane, not functional behavior.
- If files are added under this subtree, they inherit this annotation unless overridden.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wintab/pktdef.h`

**Purpose**
- Macro-driven packet struct generator for Wintab: builds a `PACKET` typedef (or prefixed variants) whose fields are selected by packet bitmasks.

**Important symbols/configuration**
- Inclusion contract:
  - Must include `wintab.h` first.
  - Define `PACKETDATA` and `PACKETMODE`, optionally `PACKETNAME`.
  - Optional extension toggles like `PACKETTILT`, `PACKETFKEYS` set to `PKEXT_ABSOLUTE`/`PKEXT_RELATIVE`.
- Token-concatenation helpers: `__PFX`, `__IFX`, `__SFX*` create per-format names.
- Field gating via compile-time tests:
  - `#if (__DATA & PK_X)` etc. controls presence of each member.
  - Pressure fields switch type (`int` relative vs `UINT` absolute) using `__MODE`.
- Optional extension fields compiled unless `NOWTEXTENSIONS` is set.
- Undef cleanup at end avoids macro leakage between multiple includes.

**Dependencies**
- Directly depends on constants/types from `wintab.h` (`PK_*`, `HCTX`, `ORIENTATION`, `ROTATION`, `TILT`, extension constants).
- Assumes Windows-era memory model macros (`NEAR`, `FAR`) exist from platform headers/toolchain.

**Integration role**
- Lets Qt/consumers define packet layout exactly matching requested `LOGCONTEXT.lcPktData/lcPktMode`, minimizing payload and enforcing ABI-consistent parsing of tablet packets.

**Risks**
- Silent ABI mismatch risk: if `PACKETDATA/PACKETMODE` used for struct generation diverge from values passed to `WTOpen`, packet reads become misinterpreted.
- Multi-include macro complexity can cause hard-to-debug name collisions if `PACKETNAME` discipline is poor.
- Legacy 16/32-bit compatibility constructs may be brittle on modern compilers if surrounding headers/macros differ.

**Study notes**
- Read this as a C preprocessor template, not a normal header.
- Validate packet definitions by tracing both compile-time struct fields and runtime `lcPktData/lcPktMode`.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wintab/qt_attribution.json`

**Purpose**
- Qt third-party attribution manifest entry for Wintab API.

**Important symbols/configuration**
- `Id`: `wintab`, `Name`: `Wintab API`, `QDocModule`: `qtgui`.
- `QtUsage`: used in Windows platform plugin; can be avoided with `-no-feature-tabletevent`.
- `Files`: `pktdef.h`, `wintab.h` (scope of bundled third-party code).
- License metadata:
  - `License`: `LCS-Telegraphics License`
  - `LicenseId`: `LicenseRef-Lcs-Telegraphics`
  - `Copyright`.
- `PackageComment`: upstream URL considered stale/final; no CPE/PURL.

**Dependencies**
- Consumed by Qt documentation/release/compliance tooling, not runtime code.

**Integration role**
- Connects vendored headers to Qt’s attribution and feature-level usage statement (tablet events on Windows).

**Risks**
- If upstream/source status changes, this static “final/no updates” comment may become outdated.
- `Files` list must stay aligned with actual bundled content to avoid compliance drift.

**Study notes**
- Useful cross-reference when auditing why this code exists and how to disable related functionality at build time.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/wintab/wintab.h`

**Purpose**
- Core legacy Wintab C API header defining message IDs, packet bitmasks, info categories, context structures, extension tags, and function prototypes for tablet input on Windows.

**Important symbols/configuration**
- Message constants: `WT_PACKET`, `WT_CTXOPEN`, etc. with base `WT_DEFBASE`.
- Packet mask bits (`PK_*`) define selectable packet content.
- `LOGCONTEXT[A/W]` is the central configuration struct (`lcPktData`, `lcPktMode`, coordinate transforms, sensitivity, system mode).
- Info taxonomy via `WTI_*` categories and `*_MAX`/field IDs (`WTInfo` query model).
- Context option/status/lock flags: `CXO_*`, `CXS_*`, `CXL_*`.
- Extension model:
  - Packet mode constants: `PKEXT_ABSOLUTE`, `PKEXT_RELATIVE`.
  - Extension tags: `WTX_FKEYS`, `WTX_TILT`, etc.
- API surface:
  - Core context and packet functions (`WTInfo`, `WTOpen`, `WTPacket`, queue APIs).
  - Manager/config/hook APIs (`WTMgr*`).
  - A/W and `UNICODE` dispatch macros on Win32.
- Compile-time feature gates: many `NO*` macros (`NOWTMESSAGES`, `NOWTEXTENSIONS`, `NOWTFUNCTIONS`, etc.) strip sections.

**Dependencies**
- Requires Win32 type/macros ecosystem (`DWORD`, `HWND`, `LPVOID`, `WINAPI`, `DECLARE_HANDLE`, etc.), typically via Windows headers included before/around this header.
- Paired with `pktdef.h` for concrete packet struct generation.

**Integration role**
- Defines the external contract Qt’s Windows tablet support relies on when using Wintab as backend.
- Serves as vendored compatibility layer for old/stable de facto API.

**Risks**
- Legacy API/ABI assumptions (16/32-bit compatibility, `FAR/NEAR`, ordinal comments) may conflict with modern build environments.
- Incorrect `LOGCONTEXT` setup (`lcPktData/lcPktMode`) causes subtle runtime data interpretation bugs.
- API is effectively unmaintained (per attribution), so vendor-specific driver quirks are likely and fixes upstream are unlikely.
- Mixed ANSI/Unicode entrypoints and many conditional macros increase configuration/test matrix complexity.

**Study notes**
- Start from call flow: `WTInfo` (discover) -> populate `LOGCONTEXT` -> `WTOpen` -> consume `WT_PACKET` messages/`WTPacket`.
- Keep a mapping sheet of `PK_*` bits to generated packet fields (via `pktdef.h`) during audits.
- For modernization analysis, identify which `NOWT*` sections are actually used by Qt to reduce surface area.

