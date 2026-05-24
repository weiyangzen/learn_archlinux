# Research: sources/desktop/plasma-workspace/kcms/fonts/devicepixelratiohelper.cpp

Source group: `group-012563-ee1c509ea5b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/fonts/CMakeLists.txt`
- **Purpose:** Builds and installs the Fonts KCM plugin, its static helper library, config-generated classes, init symlink, and test/update subdirs.
- **Important symbols/configuration:** `kcm_fonts_static`, `kcm_fonts`, `kcmutils_add_qml_kcm`, `kcmutils_generate_module_data`, `kconfig_add_kcfg_files`, `HAVE_X11` conditional links, `X-KDE-Init` symlink output `kcm_fonts_init.so`.
- **Dependencies:** Qt (`Core`, `Xml`, `Quick`, `GuiPrivate` on X11), KF6 (`I18n`, `WindowSystem`, `KCMUtils`, `KCMUtilsQuick`), local `kfontinst`, `krdb`, X11/Xft/XCB when enabled.
- **Integration role:** Central build wiring for runtime objects used by System Settings Fonts module and kcminit startup hook.
- **Risks:** X11-only paths (`xrdb`, private Qt API) can diverge from Wayland behavior; symlink-based init artifact is fragile if install layout changes.
- **Study notes:** Track which sources are in static lib vs plugin target; this affects symbol visibility and link-time behavior.

## `sources/desktop/plasma-workspace/kcms/fonts/Messages.sh`
- **Purpose:** Extracts translatable strings into `kcm_fonts.pot`.
- **Important symbols/configuration:** Uses `$EXTRACTRC` on `*.kcfg` and `$XGETTEXT` on `*.cpp`/`*.qml`.
- **Dependencies:** KDE translation toolchain env vars and shell utilities (`find`).
- **Integration role:** i18n pipeline hook for localization updates.
- **Risks:** Misses strings in non-matching file types; relies on environment variables being set by build tooling.
- **Study notes:** Confirms `.kcfg` labels and C++/QML UI text are translation-scanned.

## `sources/desktop/plasma-workspace/kcms/fonts/devicepixelratiohelper.cpp`
- **Purpose:** Runtime helper exposing accurate DPR from `QQuickWindow`, with change tracking.
- **Important symbols/configuration:** `setWindow`, `eventFilter`, `QEvent::DevicePixelRatioChange`, `updateDevicePixelRatio`, signal emissions.
- **Dependencies:** Qt Quick window/events, QObject event filtering.
- **Integration role:** Bridges QML DPR limitations by feeding UI preview code accurate scaling.
- **Risks:** If `window` is never set, DPR stays default `1.0`; only updates on DPR-change events.
- **Study notes:** Lifecycle handling is careful (`removeEventFilter` before swapping window).

## `sources/desktop/plasma-workspace/kcms/fonts/devicepixelratiohelper.h`
- **Purpose:** Declares QML-exposed helper class for device pixel ratio accuracy.
- **Important symbols/configuration:** `QML_ELEMENT`, `Q_PROPERTY(devicePixelRatio, window)`, `QPointer<QQuickWindow>`.
- **Dependencies:** Qt QML registration + `QQuickWindow`.
- **Integration role:** Instantiable from QML in the Fonts KCM to drive preview rendering scale.
- **Risks:** Temporary workaround by design; may become stale once Qt fixes `Screen.devicePixelRatio`.
- **Study notes:** Header comment documents exact bug motivation (150% scaling reporting issue).

## `sources/desktop/plasma-workspace/kcms/fonts/fontinit.cpp`
- **Purpose:** Defines exported `kcminit()` to seed X resources (`Xft.dpi`) at startup.
- **Important symbols/configuration:** `Q_DECL_EXPORT void kcminit()`, `xftDpi()`, `xrdb -merge -nocpp`.
- **Dependencies:** KDE config (`KConfigGroup`), `krdb` helper, `QProcess`, X11-side `xrdb`.
- **Integration role:** Early-session initialization path (`kcm_fonts_init.so`) separate from interactive KCM UI.
- **Risks:** Blocks with `waitForFinished(-1)`; assumes `xrdb` exists and X11-style resource flow is relevant.
- **Study notes:** Returns early if DPI invalid (`<=0`) to avoid writing bad state.

## `sources/desktop/plasma-workspace/kcms/fonts/fonts.cpp`
- **Purpose:** Main KCM controller implementation (load/save, font dialogs, AA/hinting/subpixel models, preview provider setup).
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON`, `KFonts`, `FontsData`, `save()/load()`, DBus `refreshFonts`, `runRdb(...)`, `adjustFont`, `adjustAllFonts`.
- **Dependencies:** Qt UI/DBus/QML, KF6 KCM APIs, `KFontChooserDialog`, `KWindowSystem`, local `KXftConfig`, `PreviewImageProvider`, `krdb`.
- **Integration role:** Core bridge between UI, generated settings objects, fontconfig/X resources, and session-wide font refresh.
- **Risks:** X11-specific branches guarded by `HAVE_X11` and runtime platform checks can create backend divergence; preview provider mutates global Xft config transiently via apply/restore.
- **Study notes:** `setNeedsSave(false)` after load intentionally suppresses false-dirty state from font substitution.

## `sources/desktop/plasma-workspace/kcms/fonts/fonts.h`
- **Purpose:** Declares `KFonts` KCM class and QML-visible properties/signals.
- **Important symbols/configuration:** Properties for `fontsSettings`, `fontsAASettings`, option models, current indices, `imageProviderReady`; invokables `adjustAllFonts/adjustFont`.
- **Dependencies:** `KQuickManagedConfigModule`, generated settings classes, Qt item models.
- **Integration role:** Public interface contract used by QML view and plugin factory.
- **Risks:** Index-based mapping for subpixel/hinting assumes enum ordering consistency.
- **Study notes:** Signals indicate UX hooks (`fontTooSmall`, `aliasingChangeApplied`) beyond raw config writes.

## `sources/desktop/plasma-workspace/kcms/fonts/fontsaasettings.cpp`
- **Purpose:** Implements anti-aliasing/hinting/subpixel/exclusion logic with a custom store layered on generated `FontsAASettingsBase`.
- **Important symbols/configuration:** `FontAASettingsStore`, change flags (`m_*Changed`), `save()/load()`, KConfig sync to `kdeglobals[General]` (`XftSubPixel`, `XftAntialias`, `XftHintStyle`), `usrSave()` override.
- **Dependencies:** `KXftConfig`, `KSharedConfig`, `KPropertySkeletonItem`, generated base class.
- **Integration role:** Converts UI property changes into fontconfig + KDE config state while preserving “vendor default” semantics (`NotSet`) and local-config detection.
- **Risks:** Multiple state layers (fontconfig XML + kdeglobals + skeleton items) can desync if partial writes fail; `excludeStateProxy` currently hardcoded false.
- **Study notes:** `setAntiAliasing(false)` forcibly sets subpixel `None`; reenabling restores default if needed.

## `sources/desktop/plasma-workspace/kcms/fonts/fontsaasettings.h`
- **Purpose:** Declares AA settings wrapper class and Q_PROPERTIES exposed to QML/KCM logic.
- **Important symbols/configuration:** Properties for exclude range, AA toggle, `dpi` proxy to `forceFontDPI`, enum-based `subPixel`/`hinting`, immutable flag.
- **Dependencies:** `FontsAASettingsBase`, `KXftConfig` enums.
- **Integration role:** Typed facade around skeleton items and custom save path.
- **Risks:** `m_isAaImmutable` member appears unused directly (actual immutable check delegated to store).
- **Study notes:** `usrSave()` override is key: commits custom fontconfig writes before base persistence.

## `sources/desktop/plasma-workspace/kcms/fonts/fontsaasettingsbase.kcfg`
- **Purpose:** Defines generated config schema for AA base settings.
- **Important symbols/configuration:** Config file `kcmfonts`, group `General`, entry `forceFontDPI` (UInt, default `0`).
- **Dependencies:** KDE KConfigXT generator.
- **Integration role:** Provides persistent DPI override field used by AA settings object and X11 save/init paths.
- **Risks:** DPI entry is X11-oriented by label; semantics may not map to non-X11 backends.
- **Study notes:** Minimal schema; most AA/hint/subpixel state is handled via custom fontconfig store, not this kcfg.

## `sources/desktop/plasma-workspace/kcms/fonts/fontsaasettingsbase.kcfgc`
- **Purpose:** KConfigXT codegen directives for `FontsAASettingsBase`.
- **Important symbols/configuration:** `ClassName=FontsAASettingsBase`, mutators/default getters/properties/notifiers enabled.
- **Dependencies:** `kconfig_compiler`.
- **Integration role:** Generates base C++ class that `FontsAASettings` extends.
- **Risks:** Generator option changes can break expected property/signal API used in subclass.
- **Study notes:** `ParentInConstructor=true` aligns with QObject ownership patterns in module.

## `sources/desktop/plasma-workspace/kcms/fonts/fontssettings.kcfg`
- **Purpose:** Declares primary UI font entries stored in `kdeglobals`.
- **Important symbols/configuration:** Entries `font`, `fixed`, `smallestReadableFont`, `toolBarFont`, `menuFont`, `WM/activeFont`; defaults use Noto Sans/Hack with explicit `Regular`.
- **Dependencies:** KConfigXT font type serialization.
- **Integration role:** Authoritative schema for user interface font choices shown/edited by KCM.
- **Risks:** Hardcoded default families may be unavailable on some systems (runtime substitution expected).
- **Study notes:** Separate `WM` group for window title font indicates cross-component consumers.

## `sources/desktop/plasma-workspace/kcms/fonts/fontssettings.kcfgc`
- **Purpose:** KConfigXT generation config for `FontsSettings`.
- **Important symbols/configuration:** `ClassName=FontsSettings`, `Notifiers=font,fixed`.
- **Dependencies:** `kconfig_compiler`.
- **Integration role:** Produces generated settings class consumed by `FontsData/KFonts`.
- **Risks:** Limited notifier list may require manual signals for other fields if UI expects reactive updates.
- **Study notes:** Properties/mutators/default getters all generated, reducing handwritten config glue.

## `sources/desktop/plasma-workspace/kcms/fonts/kcm_fonts.json`
- **Purpose:** Plugin metadata for System Settings registration, discoverability, and localization.
- **Important symbols/configuration:** `KPlugin` block (`Name`, `Description`, icon, bug URL), `FormFactors`, `X-DocPath`, `X-KDE-Init-Phase`, search keywords, parent category `font`, weight.
- **Dependencies:** KDE plugin loader + System Settings indexing.
- **Integration role:** Enables KCM listing/navigation/help and localized search hits across many languages.
- **Risks:** Very large keyword surface can drift from actual feature set; metadata mistakes affect discoverability, not core logic.
- **Study notes:** `X-KDE-Init-Phase: 0` aligns with startup init integration (`kcminit` symlink target).

## `sources/desktop/plasma-workspace/kcms/fonts/kxftconfig.cpp`
- **Purpose:** Reads/modifies/applies fontconfig XML for subpixel/hinting/AA/exclusion ranges, including merge and atomic write logic.
- **Important symbols/configuration:** `KXftConfig::reset/apply`, parsing helpers (`readContents`, `getEntry`, `strToType/Style`), apply helpers (`applySubPixelType`, `applyHintStyle`, `applyAntiAliasing`, `applyExcludeRange`), local/global config precedence, `FcAtomic*` write path.
- **Dependencies:** `HAVE_FONTCONFIG`, Fontconfig C API, Qt XML/file APIs, `QX11Info::appDpiY()` for point/pixel conversions, KDE i18n.
- **Integration role:** Low-level backend used by AA settings + preview pipeline to persist and temporarily override rendering knobs.
- **Risks:** Complex XML node matching and mutation is brittle; comments in code note historical compare-operator quirks and target ambiguity; reliance on X11 DPI helper/private API.
- **Study notes:** Handles stale-file race by reloading if timestamp changed before write, then reapplying intended settings.

## `sources/desktop/plasma-workspace/kcms/fonts/kxftconfig.h`
- **Purpose:** Declares `KXftConfig` API and state structs for fontconfig items.
- **Important symbols/configuration:** Nested structs (`SubPixel`, `Hint`, `Hinting`, `AntiAliasing`, `Exclude`), enums, `changed()`, `*HasLocalConfig()`, conversion/description helpers.
- **Dependencies:** `HAVE_FONTCONFIG`, Qt DOM/time/types.
- **Integration role:** Contract consumed by KCM logic and preview code to query/update effective font rendering settings.
- **Risks:** API exposes mutable state transitions where “NotSet” and removal semantics must be handled carefully by callers.
- **Study notes:** Header shows intended abstraction: “vendor/default vs local override” is first-class.

## `sources/desktop/plasma-workspace/kcms/fonts/previewimageprovider.cpp`
- **Purpose:** Produces preview images for selected subpixel/hinting settings.
- **Important symbols/configuration:** `requestImage(id, ...)`, ID parsing format `subpixel_hinting_dpr`, temporary `KXftConfig` override then restore, `PreviewRenderEngine::drawAutoSize`.
- **Dependencies:** Qt Quick image provider, application palette, `KXftConfig`, preview render engine.
- **Integration role:** QML image source backend for live font rendering previews in settings UI.
- **Risks:** Mutates global fontconfig settings in-process during preview generation; concurrent calls could race or briefly affect other rendering.
- **Study notes:** Returns empty image on malformed ID; always forces AA enabled and clears exclude range during preview rendering.

## `sources/desktop/plasma-workspace/kcms/fonts/previewimageprovider.h`
- **Purpose:** Declares image provider used by QML for preview requests.
- **Important symbols/configuration:** Inherits `QQuickImageProvider`, stores base `QFont`, overrides `requestImage`.
- **Dependencies:** Qt Quick + QFont.
- **Integration role:** Lightweight interface layer registered in `KFonts::load()` under provider name `preview`.
- **Risks:** State is minimal, but preview correctness depends on caller-provided ID encoding.
- **Study notes:** Constructor-level font capture means preview family baseline comes from current settings at provider creation time.

## `sources/desktop/plasma-workspace/kcms/fonts/previewrenderengine.cpp`
- **Purpose:** Converts Qt font traits to Fontconfig style tuple and renders preview text via `CFcEngine`.
- **Important symbols/configuration:** `qtToFcWeight`, `qtToFcWidth`, `qtToFcSlant`, `qtToFcStyle`, `drawAutoSize`, optional `FcInitReinitialize`.
- **Dependencies:** `HAVE_FONTCONFIG`, Fontconfig constants/macros from `Fc.h`, `KFI::CFcEngine`, Qt font introspection.
- **Integration role:** Rendering backend for image provider, ensuring preview reflects selected typography/style semantics.
- **Risks:** Mapping tables must track Qt/Fontconfig constant evolution; compile-time macros (`KFI_HAVE_MEDIUM_WEIGHT`, `KFI_FC_NO_WIDTHS`) alter behavior.
- **Study notes:** DPR enters through pixel-size scaling (`qRound(info.pixelSize() * dpr)`), tied to helper-corrected window DPR.

## `sources/desktop/plasma-workspace/kcms/fonts/previewrenderengine.h`
- **Purpose:** Declares `PreviewRenderEngine` wrapper around `KFI::CFcEngine`.
- **Important symbols/configuration:** `drawAutoSize(...)` API, constructor `init` flag.
- **Dependencies:** `FcEngine.h`, `kxftconfig.h`, Qt image types, `HAVE_FONTCONFIG`.
- **Integration role:** Narrow interface consumed by preview provider for one-shot image rendering.
- **Risks:** Entire class gated by `HAVE_FONTCONFIG`; callers must be consistent with build flags.
- **Study notes:** Thin adapter layer, most logic lives in `.cpp` mapping functions and base engine.

