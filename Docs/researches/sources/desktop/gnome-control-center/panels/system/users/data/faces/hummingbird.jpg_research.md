# Research: sources/desktop/gnome-control-center/panels/system/users/data/faces/hummingbird.jpg

Source group: `group-010134-7b67553c3109`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/guitar2.jpg`

- **Purpose**
  - Stock avatar image asset for GNOME Control Center’s Users panel (predefined face options).

- **Important symbols/configuration**
  - Format: JPEG, progressive, 8-bit, 3 channels.
  - Dimensions: 512×512.
  - JFIF density: 72×72 DPI.
  - EXIF includes `Software=GIMP 2.10.8`, `ModifyDate=2019:02:04 18:48:41`.
  - File size: 39,121 bytes.
  - SHA-256: `5b73f8fc7b6facd22149a972735a2d18f351d5f4eaf1f57b6f25553485c3c711`.

- **Dependencies**
  - Build-system inclusion via `panels/system/users/meson.build` entry: `data/faces/guitar2.jpg`.

- **Integration role**
  - Installed with the Users panel face asset list; consumed by face-picker UI logic as a static data file (no executable behavior).

- **Risks**
  - Binary asset: review diffs are opaque.
  - Visual/quality regressions only detectable by runtime/UI inspection.
  - Metadata leakage risk is low here (editing tool/timestamp only).

- **Study notes**
  - This file appears to be a curated/resized image (GIMP metadata, square 512 output), matching the panel’s uniform avatar set style.

---

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/headphones.jpg`

- **Purpose**
  - Stock Users-panel avatar option (headphones-themed image).

- **Important symbols/configuration**
  - JPEG progressive, 512×512, 8-bit RGB-like 3-component.
  - JFIF density: 72×72 DPI.
  - EXIF: `Software=GIMP 2.10.8`, `ModifyDate=2019:02:04 18:45:45`.
  - File size: 50,165 bytes.
  - SHA-256: `c3f5149e761c33036c4510cc66b397da6a5fec76e09685b3b9f271217f8dccb1`.

- **Dependencies**
  - Referenced in `meson.build` as `data/faces/headphones.jpg`.

- **Integration role**
  - One member of the predefined face bundle installed for user profile image selection.

- **Risks**
  - Same binary review limitation.
  - Asset-size growth can affect package size cumulatively if many files change.

- **Study notes**
  - Same production pipeline pattern as adjacent assets (GIMP metadata/time window), indicating batch-prepared avatar assets.

---

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/hummingbird.jpg`

- **Purpose**
  - Stock Users-panel face image (hummingbird-themed option).

- **Important symbols/configuration**
  - JPEG progressive, 512×512, 3 components.
  - JFIF density: 72×72 DPI.
  - EXIF: `Software=GIMP 2.10.8`, `ModifyDate=2019:02:04 18:46:57`.
  - File size: 44,924 bytes.
  - SHA-256: `b3e1227f3fddbf8d0f3072c2f4d81d8de8bdacc6abdb3dd66ec5a38eccf6bda2`.

- **Dependencies**
  - Listed in `meson.build`: `data/faces/hummingbird.jpg`.

- **Integration role**
  - Static selectable avatar in the Users face catalog.

- **Risks**
  - Quality/compression artifacts must be validated visually.
  - Non-deterministic re-export could alter bytes without visible UI change (important for reproducible packaging checks).

- **Study notes**
  - Metadata and dimensions are consistent with the curated face set convention.

---

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/mountain.jpg`

- **Purpose**
  - Stock Users-panel face image (mountain-themed option).

- **Important symbols/configuration**
  - JPEG progressive, 512×512.
  - JFIF density: 300×300 DPI (notably different from most peers at 72×72).
  - EXIF carries camera-origin fields: `Make=Canon`, `Model=Canon EOS 6D`, plus `Software=GIMP 2.10.8`, `ModifyDate=2019:02:04 18:49:06`.
  - File size: 42,261 bytes.
  - SHA-256: `6ecfeb9a7b08fcecba1c48e841ef90468a788aad530b582821cbc20d704229fe`.

- **Dependencies**
  - Registered in `meson.build` as `data/faces/mountain.jpg`.

- **Integration role**
  - Same avatar-catalog role, but source lineage appears photographic/camera-origin before GIMP processing.

- **Risks**
  - Richer EXIF than peers can carry extra metadata unexpectedly.
  - DPI inconsistency (300 vs 72) is typically harmless for UI raster rendering but may matter for tooling that interprets print resolution metadata.

- **Study notes**
  - This is the only file in this set clearly preserving camera EXIF lineage; candidate for metadata normalization if strict asset hygiene is required.

---

## FILE: `sources/desktop/gnome-control-center/panels/system/users/data/faces/plane.jpg`

- **Purpose**
  - Stock Users-panel avatar option (plane-themed image).

- **Important symbols/configuration**
  - JPEG progressive, 512×512, 3 components.
  - JFIF density: 72×72 DPI.
  - EXIF: `Software=GIMP 2.10.8`, `ModifyDate=2019:02:04 18:47:27`.
  - File size: 65,115 bytes (largest among the five).
  - SHA-256: `197af96e234d1c3b12f307a9cbf855f3d209f58eaa5ba9b75f510b44555c3c7d`.

- **Dependencies**
  - Included in `meson.build` as `data/faces/plane.jpg`.

- **Integration role**
  - Static predefined face in the Users panel image set.

- **Risks**
  - Larger compressed size may indicate higher detail/noise; can produce stronger compression artifacts or package-size impact compared to peers.
  - Binary change auditing requires side-by-side visual check.

- **Study notes**
  - Follows the same GIMP-batch timestamp pattern and dimension normalization as the rest of the curated set, despite larger byte size.

