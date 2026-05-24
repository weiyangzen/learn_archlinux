# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-128.png

Source group: `group-023747-c2bfea5bcf0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-120.png`
- **Purpose:** 120×120 PNG favicon/touch icon asset for high-DPI/mobile contexts.
- **Important symbols/config:** `IHDR` = 120×120, RGBA (`bit depth 8`, `color type 6`), embedded `iCCP` (GIMP built-in sRGB), `tEXt` create/modify timestamps (`2023-07-31`), EXIF software tag `GIMP 2.10.34`.
- **Dependencies:** Consumed by browser favicon/touch-icon declarations in HTML/manifest (not shown here).
- **Integration role:** One size variant in a multi-resolution favicon set for `dots-viewer` static hosting.
- **Risks/study notes:** Contains rich metadata/thumbnail EXIF chunks that increase file size; worth stripping for production if caching/bandwidth matters.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-128.png`
- **Purpose:** 128×128 icon variant (commonly used by web app manifests/legacy launcher contexts).
- **Important symbols/config:** `IHDR` 128×128, RGBA, same sRGB ICC and GIMP/EXIF timestamp pattern as other large variants.
- **Dependencies:** HTML/manifest icon-size mapping.
- **Integration role:** Fills a standard square size slot in the icon matrix.
- **Risks/study notes:** Verify this size is actually referenced; otherwise it is dead weight.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-152.png`
- **Purpose:** 152×152 Apple touch-icon style size.
- **Important symbols/config:** `IHDR` 152×152 RGBA; same embedded ICC/EXIF metadata family.
- **Dependencies:** Likely linked via `<link rel="apple-touch-icon" sizes="152x152">`.
- **Integration role:** iOS-specific/retina touch icon slot.
- **Risks/study notes:** Keep if iOS home-screen install is needed; otherwise optional.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-16.png`
- **Purpose:** 16×16 classic favicon size for tabs/bookmarks.
- **Important symbols/config:** `IHDR` 16×16, indexed color (`color type 3`) with `PLTE`/`tRNS`; unlike larger RGBA variants.
- **Dependencies:** Browser favicon fallback behavior.
- **Integration role:** Smallest compatibility icon; usually paired with `favicon.ico` or `favicon.png`.
- **Risks/study notes:** Indexed palette can reduce size but may degrade edge quality; verify legibility at 16px.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-180.png`
- **Purpose:** 180×180 Apple touch icon size (modern iOS common target).
- **Important symbols/config:** `IHDR` 180×180 RGBA; same GIMP/sRGB metadata footprint.
- **Dependencies:** Apple touch-icon link in page head.
- **Integration role:** Primary iOS home-screen icon size.
- **Risks/study notes:** Important size; keep unless app does not target add-to-home-screen.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-192.png`
- **Purpose:** 192×192 Android/PWA manifest icon size.
- **Important symbols/config:** `IHDR` 192×192 RGBA, sRGB ICC profile, EXIF/tEXt metadata.
- **Dependencies:** `manifest.json` icon entries (expected).
- **Integration role:** Key installable-web-app icon.
- **Risks/study notes:** Missing/incorrect manifest wiring here would break install polish.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-196.png`
- **Purpose:** 196×196 non-standard/legacy launcher favicon size.
- **Important symbols/config:** `IHDR` 196×196 RGBA with same metadata pattern.
- **Dependencies:** Only useful if explicitly referenced by older platform conventions.
- **Integration role:** Compatibility padding for older Android/Chrome behavior.
- **Risks/study notes:** Candidate for removal if unreferenced.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-228.png`
- **Purpose:** 228×228 large icon variant for high-density launchers/splash contexts.
- **Important symbols/config:** `IHDR` 228×228 RGBA; same embedded profile/EXIF footprint.
- **Dependencies:** Must be explicitly declared to be used.
- **Integration role:** Extra-large fallback in the icon bundle.
- **Risks/study notes:** Uncommon size; verify necessity vs payload cost.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-32.png`
- **Purpose:** 32×32 favicon size for browser UI/high-DPI tab contexts.
- **Important symbols/config:** `IHDR` 32×32 RGBA; includes ICC + EXIF metadata unlike minimal 16×16 `favicon.png`.
- **Dependencies:** Browser icon selection heuristics and link tags.
- **Integration role:** Standard desktop favicon companion to 16×16.
- **Risks/study notes:** Metadata overhead is relatively large compared to pixel content.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-57.png`
- **Purpose:** 57×57 legacy Apple touch icon size.
- **Important symbols/config:** `IHDR` 57×57 RGBA, same GIMP metadata family.
- **Dependencies:** Older iOS icon mappings.
- **Integration role:** Backward-compatibility slot.
- **Risks/study notes:** Likely optional for modern-only support.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-76.png`
- **Purpose:** 76×76 legacy iPad touch icon size.
- **Important symbols/config:** `IHDR` 76×76 RGBA; metadata pattern consistent with other generated sizes.
- **Dependencies:** Apple touch-icon declarations for older iPad targets.
- **Integration role:** Legacy tablet compatibility.
- **Risks/study notes:** Potentially removable if legacy iOS is out of scope.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon-96.png`
- **Purpose:** 96×96 mid-size icon variant (some launcher/manifest ecosystems).
- **Important symbols/config:** `IHDR` 96×96 RGBA, ICC/exif/tEXt metadata included.
- **Dependencies:** Explicit manifest/head linkage.
- **Integration role:** Fills intermediate size coverage.
- **Risks/study notes:** Confirm actual runtime use; otherwise trim.

### `sources/multimedia/gstreamer/subprojects/gst-devtools/dots-viewer/static/images/favicon.png`
- **Purpose:** Default lightweight favicon fallback.
- **Important symbols/config:** `IHDR` 16×16, indexed palette (`PLTE`) + `tRNS`, minimal chunk set (`gAMA`, `pHYs`, `tIME`) compared to other files.
- **Dependencies:** Direct browser request for `/favicon.png` or HTML `<link rel="icon" href=".../favicon.png">`.
- **Integration role:** Baseline icon when size-specific assets are not requested.
- **Risks/study notes:** Visual differs from richer RGBA set if exported separately; verify branding consistency across all sizes.

