## CHUNK Notes — `sources/desktop/sddm/data/themes/maldives/background.jpg` (bytes 262144–524288)

### Purpose
This chunk is a middle segment of a JPEG binary used as the default login background image for the SDDM `maldives` theme.

### Important symbols/configuration
- `theme.conf` sets:
  - `background=background.jpg`
- `Main.qml` background loader:
  - `source: Qt.resolvedUrl(config.background)` (line 60)
  - fallback to `config.defaultBackground` on `Image.Error` (lines 63–66)

### Dependencies
- Runtime dependency on SDDM/QML image decoding (`Image`/`Background` component behavior).
- Depends on theme config keys (`background`, `defaultBackground`) being valid.

### Integration role
- Visual asset in the theme pipeline:
  - `theme.conf` chooses the file.
  - QML resolves and renders it fullscreen with `Image.PreserveAspectCrop`.
  - If loading fails, theme switches to default background.

### Risks
- Binary corruption in this chunk can make decode fail, triggering fallback or broken visuals.
- Large file size (`~1007K`) may increase theme load/render cost on low-end systems.
- Historical EXIF metadata is embedded (camera/model/timestamp/copyright), which may be unnecessary for login assets.

### Study notes
- The chunk itself is non-textual and not semantically inspectable beyond being JPEG payload.
- File-level metadata indicates baseline JPEG, 2592x1754, 96 DPI, with EXIF from a Samsung Digimax/Kenox camera.
- For further source research, pair this with:
  - `sources/desktop/sddm/data/themes/maldives/theme.conf`
  - `sources/desktop/sddm/data/themes/maldives/Main.qml` (background handling block).
