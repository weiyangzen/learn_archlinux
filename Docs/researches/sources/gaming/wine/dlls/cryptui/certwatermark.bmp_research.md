# Research: sources/gaming/wine/dlls/cryptui/certwatermark.bmp

Source group: `group-018586-3990608ddaae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/cryptui/Makefile.in`
- **Purpose:** Build recipe for Wine’s `cryptui.dll` module.
- **Important symbols/configuration:** `MODULE=cryptui.dll`, `IMPORTLIB=cryptui`, `SOURCES=cryptui.rc main.c`, `EXTRADLLFLAGS=-Wb,--prefer-native`, `DELAYIMPORTS=wintrust urlmon`.
- **Dependencies:** Direct imports: `uuid`, `crypt32`, `ole32`, `comctl32`, `comdlg32`, `user32`, `gdi32`, `advapi32`; delayed: `wintrust`, `urlmon`.
- **Integration role:** Defines link/runtime contract for UI + crypto/store dialogs implemented in `main.c` and resources from `cryptui.rc`.
- **Risks:** `--prefer-native` can alter behavior vs builtin implementation; delayed imports can fail late at runtime; tight dependency on Windows UI libraries.
- **Study notes:** Cross-check imported DLL usage against exported APIs in `cryptui.spec` and controls/resources in `cryptui.rc`.

### FILE: `sources/gaming/wine/dlls/cryptui/cert.bmp`
- **Purpose:** Bitmap asset for normal certificate status icon.
- **Important symbols/configuration:** BMP signature `BM`; appears to be small paletted image (header indicates 4bpp, typical icon-sized dimensions).
- **Dependencies:** Consumed via resource script (`IDB_CERT` in `cryptui.rc`/`cryptuires.h`).
- **Integration role:** Shown in certificate view dialogs (general/status area).
- **Risks:** Palette/index-color assets are sensitive to rendering differences and scaling artifacts.
- **Study notes:** Verify actual rendered appearance in dialog controls using `IDC_CERTIFICATE_ICON`.

### FILE: `sources/gaming/wine/dlls/cryptui/certerror.bmp`
- **Purpose:** Bitmap asset for error certificate status icon.
- **Important symbols/configuration:** BMP, paletted style similar to `cert.bmp` (4bpp icon-like resource).
- **Dependencies:** Bound as `IDB_CERT_ERROR`.
- **Integration role:** Visual indicator for invalid/revoked/bad-signature states.
- **Risks:** Mis-association with status mapping would invert user trust cues.
- **Study notes:** Trace status-string IDs (`IDS_CERTIFICATE_BAD_*`) to icon selection logic in code.

### FILE: `sources/gaming/wine/dlls/cryptui/certheader.bmp`
- **Purpose:** Header/banner bitmap for certificate wizard/dialog pages.
- **Important symbols/configuration:** BMP with larger square-ish dimensions than status icons; 4bpp paletted.
- **Dependencies:** Referenced as `IDB_CERT_HEADER`.
- **Integration role:** Branding/section header graphics in wizard-style dialogs.
- **Risks:** Fixed-size bitmap can clip/stretch in DPI scaling or non-default fonts.
- **Study notes:** Check placement in wizard pages and fallback behavior under high DPI.

### FILE: `sources/gaming/wine/dlls/cryptui/certwarning.bmp`
- **Purpose:** Bitmap asset for warning certificate status icon.
- **Important symbols/configuration:** BMP, paletted icon resource (same family as `cert.bmp`/`certerror.bmp`).
- **Dependencies:** Referenced as `IDB_CERT_WARNING`.
- **Integration role:** Represents non-fatal trust/path warnings.
- **Risks:** Ambiguous iconography can reduce clarity between warning vs error.
- **Study notes:** Validate mapping to strings like untrusted root/partial chain warnings.

### FILE: `sources/gaming/wine/dlls/cryptui/certwatermark.bmp`
- **Purpose:** Large watermark/background bitmap for certificate wizard pages.
- **Important symbols/configuration:** BMP with very large data block, 4bpp paletted, repetitive pattern plus embedded graphic area.
- **Dependencies:** Referenced as `IDB_CERT_WATERMARK`.
- **Integration role:** Left-pane/background art for import/export wizard dialogs.
- **Risks:** Large legacy bitmap may increase resource size and look dated; scaling issues likely on modern DPI.
- **Study notes:** Compare with wizard dialog layouts (`IDD_IMPORT_*`, `IDD_EXPORT_*`) for exact usage and anchoring.

### FILE: `sources/gaming/wine/dlls/cryptui/checks.bmp`
- **Purpose:** Bitmap strip/sprite for check visuals (likely checkbox/list indicators).
- **Important symbols/configuration:** BMP appears `64x16`, `24bpp` (unlike 4bpp assets), suggesting multi-frame/state strip.
- **Dependencies:** Referenced as `IDB_CHECKS`.
- **Integration role:** Used in list/tree UI rendering for purpose/store selection states.
- **Risks:** Color-keying/transparency assumptions differ for 24bpp resources; theme mismatch risk.
- **Study notes:** Locate code path loading `IDB_CHECKS` to confirm frame slicing and state mapping.

### FILE: `sources/gaming/wine/dlls/cryptui/cryptui.rc`
- **Purpose:** Central resource definition for `cryptui.dll`: strings, dialogs, and bitmap bindings.
- **Important symbols/configuration:** Large `STRINGTABLE` for certificate status, store/import/export wizard text; many dialog templates (`IDD_GENERAL`, `IDD_DETAIL`, `IDD_HIERARCHY`, import/export wizard pages, cert manager, select store/cert); bitmap resource assignments (`IDB_*`); language sections (`LANG_ENGLISH`, `LANG_NEUTRAL`).
- **Dependencies:** Includes `cryptuires.h`; uses common controls classes (`SysListView32`, `SysTreeView32`, `RichEdit20W`), and bitmap files in same directory.
- **Integration role:** Defines UI contract consumed by implementation code via resource IDs and control IDs.
- **Risks:** Hardcoded sizes/fonts (`MS Shell Dlg`, `Arial`) and fixed coordinates can break localization/DPI; many user-facing trust/security strings require correctness.
- **Study notes:** Map dialog/control IDs to handlers in `main.c`; audit for unimplemented flows indicated by `IDS_NO_IMPL`.

### FILE: `sources/gaming/wine/dlls/cryptui/cryptui.spec`
- **Purpose:** Export table for `cryptui.dll` APIs and ordinals.
- **Important symbols/configuration:** Mix of `stdcall` implemented entries and many `stub` entries; key callable exports include `CryptUIDlgCertMgr`, `CryptUIDlgSelectCertificate*`, `CryptUIDlgViewCertificate*`, `CryptUIWizImport`, `CryptUIWizExport`, `CryptUIWizDigitalSign`; private COM registration exports at ordinals 40–41.
- **Dependencies:** Must match implementation signatures and Windows-compatible ABI/ordinals.
- **Integration role:** Defines external compatibility surface consumed by apps calling CryptUI APIs.
- **Risks:** Numerous stubs mean partial feature coverage; wrong ordinal/signature breaks ABI compatibility; mixed A/W coverage incomplete.
- **Study notes:** Prioritize implemented-vs-stub gap analysis for commonly used APIs and add behavior tests around exported functions.

### FILE: `sources/gaming/wine/dlls/cryptui/cryptuires.h`
- **Purpose:** Resource ID header shared between resource script and C code.
- **Important symbols/configuration:** Numeric defines for strings (`IDS_*`), dialogs (`IDD_*`), bitmaps (`IDB_*`), controls (`IDC_*`), including import/export wizard and cert manager UI.
- **Dependencies:** Includes Win32 headers (`windef.h`, `winuser.h`, `commctrl.h`); consumed by `cryptui.rc` and implementation.
- **Integration role:** Stable ID namespace linking compiled resources to runtime dialog/control/message handling.
- **Risks:** ID collisions or drift between `.h` and `.rc` cause wrong text/control lookups; large flat namespace is error-prone.
- **Study notes:** Treat this as authoritative map for reverse-navigation from UI handlers to resource elements; useful for test automation selectors and localization audits.

