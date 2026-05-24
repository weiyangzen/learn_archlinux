# Research: sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosfileengineassetslibrary.mm

Source group: `group-014582-43182fa9998b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/CMakeLists.txt`
- Purpose: Defines the optional iOS Qt platform plugin that adds `NSPhotoLibrarySupport`.
- Important symbols/configuration:
- `qt_internal_add_plugin(QIosOptionalPlugin_NSPhotoLibraryPlugin)` registers plugin target.
- `OUTPUT_NAME qiosnsphotolibrarysupport`, `PLUGIN_TYPE platforms/darwin`, `CLASS_NAME QIosOptionalPlugin_NSPhotoLibrary`.
- `DEFAULT_IF FALSE` keeps it opt-in/optional.
- `DISABLE_PRECOMPILE_HEADERS ON` set explicitly for this target.
- Dependencies: iOS frameworks `AssetsLibrary`, `Foundation`, `UIKit`; Qt libs `Core`, `Gui`, `GuiPrivate`.
- Integration role: Build-system hook that wires source files and runtime plugin metadata into Qt’s iOS platform plugin system.
- Risks: Uses deprecated Apple `AssetsLibrary` framework; future iOS SDK compatibility risk.
- Study notes: Check who enables this optional plugin and under what Qt/iOS build flags.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/plugin.json`
- Purpose: Plugin metadata key exposure.
- Important symbols/configuration:
- `"Keys": ["NSPhotoLibrarySupport"]`.
- Dependencies: Consumed by Qt plugin loader via `Q_PLUGIN_METADATA`.
- Integration role: Declares capability name used by optional plugin lookup.
- Risks: Key mismatch would silently break plugin discovery.
- Study notes: Trace where `NSPhotoLibrarySupport` key is requested in iOS platform code.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/plugin.mm`
- Purpose: Implements the Qt optional plugin object for photo-library support.
- Important symbols/configuration:
- Class `QIosOptionalPlugin_NSPhotoLibrary : QObject, QIosOptionalPluginInterface`.
- `Q_PLUGIN_METADATA(... FILE "plugin.json")`, `Q_INTERFACES(...)`.
- `createImagePickerController()` returns `QIOSImagePickerController`.
- Member `QIOSFileEngineFactory m_fileEngineFactory;` installs file-engine handler for asset URLs.
- Dependencies: `qiosoptionalplugininterface.h`, `qiosfiledialog.h`, image picker controller, file-engine factory.
- Integration role: Runtime entry point connecting file dialog image picking UI with `assets-library:` file-engine handling.
- Risks: Objective-C memory management is manual (`autorelease`/RAII mix); lifecycle mistakes could surface under edge flows.
- Study notes: Confirm plugin lifetime guarantees for `m_fileEngineFactory` handler registration duration.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosfileengineassetslibrary.h`
- Purpose: Declares `QAbstractFileEngine` implementation for iOS `assets-library:` URLs.
- Important symbols/configuration:
- Class `QIOSFileEngineAssetsLibrary` overrides open/read/seek/size/fileFlags/setFileName and optional directory iteration.
- Internal state: `m_fileName`, normalized `m_assetUrl`, stream offset `m_offset`, cached `QIOSAssetData *m_data`.
- `ALAsset *loadAsset() const` is core lazy loader.
- Dependencies: Qt private file engine API, ObjC `ALAsset` forward declaration.
- Integration role: Makes photo-library assets look like readable files to Qt APIs (`QFile`, iterators).
- Risks: Relies on Qt private headers (`qabstractfileengine_p.h`) and deprecated Apple APIs; fragile across major upgrades.
- Study notes: Follow call paths from `QFile` operations to understand sync-over-async behavior.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosfileengineassetslibrary.mm`
- Purpose: Full implementation of asset-library file IO, asset enumeration, and permission-handling workarounds.
- Important symbols/configuration:
- Thread-local caches: `g_iteratorCurrentUrl`, `g_assetDataCache`.
- `ensureAuthorizationDialogNotBlocked()` spins a short event loop pre-`qApp` exec to avoid deadlock showing permission dialog.
- `QIOSAssetEnumerator`: producer/consumer buffer with GCD semaphores for async asset enumeration.
- `QIOSAssetData`: loads/caches `ALAsset` synchronously from async APIs via semaphore; fallback scans `ALAssetsGroupPhotoStream`.
- `QIOSFileEngineIteratorAssetsLibrary`: directory iterator backed by enumerator and URL cache.
- `setFileName()` rewrites Qt file-ish paths into valid `assets-library:/asset...` URL form.
- Dependencies: UIKit, `AssetsLibrary`, GCD semaphores, QtCore internals/event loop/thread-local storage.
- Integration role: Bridge between Qt synchronous file model and iOS async Photos asset retrieval.
- Risks:
- Potential blocking on semaphores and global queue work; can stall callers.
- Permission dialog timing/thread constraints; non-main-thread pre-exec path logs error and fails.
- Uses deprecated `ALAssetsLibrary`/`ALAsset`.
- Manual retain/release + async callbacks increases leak/use-after-free risk if invariants break.
- `seek()` forbids `pos == size()` (EOF seek), which may differ from some file-engine expectations.
- Study notes: High-value area for modernization to Photos framework (`PHAsset`), and for verifying deadlock/race behavior under app startup and background-thread access.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosfileenginefactory.h`
- Purpose: Registers file-engine handler that routes `assets-library:` paths to `QIOSFileEngineAssetsLibrary`.
- Important symbols/configuration:
- Class `QIOSFileEngineFactory : QAbstractFileEngineHandler`.
- `create(const QString &fileName)` checks lowercase prefix against `assets-library:`.
- `#ifndef Q_OS_TVOS` disables functionality on tvOS.
- Dependencies: Qt file-engine handler API, `qiosfileengineassetslibrary.h`.
- Integration role: Automatically intercepts file opens once factory instance exists (held by plugin object).
- Risks: Only prefix match; malformed but prefixed inputs still routed to engine.
- Study notes: Verify whether any other handlers compete for the same scheme in iOS platform plugin stack.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosimagepickercontroller.h`
- Purpose: Declares Objective-C++ image picker controller tied to Qt file dialog helper.
- Important symbols/configuration:
- `QIOSImagePickerController : UIImagePickerController <UIImagePickerControllerDelegate, UINavigationControllerDelegate>`.
- Initializer `initWithQIOSFileDialog:(QPlatformFileDialogHelper *)`.
- Dependencies: UIKit and Qt iOS file dialog helper declaration.
- Integration role: UI adapter that converts native picker outcomes into Qt dialog signals.
- Risks: Holds raw pointer to `QPlatformFileDialogHelper` without ownership semantics.
- Study notes: Confirm that dialog helper outlives picker controller through all dismissal paths.

## `sources/desktop/qtbase/src/plugins/platforms/ios/optional/nsphotolibrarysupport/qiosimagepickercontroller.mm`
- Purpose: Implements native photo picker behavior and forwards results/cancel to Qt dialog.
- Important symbols/configuration:
- In `initWithQIOSFileDialog`, sets `sourceType = PhotoLibrary` and self as delegate.
- `didFinishPickingMediaWithInfo`: reads `UIImagePickerControllerReferenceURL`, converts to `QUrl::fromLocalFile(QString::fromNSString(url.description))`, emits `filesSelected`, then `accept`.
- `imagePickerControllerDidCancel`: emits `reject`.
- Dependencies: UIKit delegate callbacks, Qt signal emission on `QPlatformFileDialogHelper`.
- Integration role: Final user-facing selection bridge from iOS picker to Qt file dialog workflow.
- Risks:
- Uses `ReferenceURL` key and URL description string conversion; behavior may be brittle/deprecated with newer iOS Photos privacy models.
- Assumes selected media URL can be represented via local-file wrapper for later `assets-library:` handling.
- Study notes: Validate modern iOS behavior where `UIImagePickerControllerReferenceURL` may be unavailable for some assets/permissions.

