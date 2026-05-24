# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/# BUG454692 file name with hash char.png

Source group: `group-013187-ed6dc48e2807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/# BUG454692 file name with hash char.png`
- **Purpose**: Regression fixture for filenames containing `#` and spaces.
- **Important symbols/config**: Mapped by `defaultImageFileName2` in `commontestdata.h`; explicitly expected in `test_imagefinder.cpp`.
- **Dependencies**: `ImageFinder::findAll`, Qt file/path handling, PNG decoder availability.
- **Integration role**: Must be discoverable as a valid wallpaper image during recursive scan.
- **Risks**: URL-style parsing can treat `#` as fragment if code path converts file path to URL incorrectly.
- **Study notes**: Verify all scan paths stay in local-file semantics before any URL normalization.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/.wallpaper.jpg`
- **Purpose**: Hidden-file fixture (`.` prefix) used to test hidden-image behavior.
- **Important symbols/config**: Referenced directly in `test_imagelistmodel.cpp` (`indexOf` expects `-1`; `addBackground` can still add it explicitly).
- **Dependencies**: `ImageListModel::load`, `indexOf`, `addBackground`; hidden-file filtering logic.
- **Integration role**: Confirms “not auto-listed, but manually addable” behavior.
- **Risks**: Policy mismatch between discovery and manual add can cause confusing UX or test flakiness across platforms.
- **Study notes**: Hidden filtering appears path-based; worth checking whether this is consistent for hidden directories and symlinked hidden targets.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/BUG454692 file name with backslash.png`
- **Purpose**: Seed file that gets renamed at test setup to a leading-backslash name.
- **Important symbols/config**: `defaultImageFileName5_orig` -> `defaultImageFileName5` via `renameBizarreFile` macro.
- **Dependencies**: `QFile::rename`, platform filename rules, finder/model/frontend path normalization.
- **Integration role**: Validates handling of unusual/escaped-looking names in discovery and model usage.
- **Risks**: Windows filename constraints and escape handling differences are the core cross-platform hazard.
- **Study notes**: This file is intentionally mutable in tests; ordering/cleanup failures can cascade into other test cases.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/BUG460287.webp`
- **Purpose**: WebP + symlink regression fixture (top-level symlink target in this testdata set).
- **Important symbols/config**: In-tree, this path is a symlink to `.BUG460287/BUG460287.webp`; the counted canonical fixture is `defaultImageFileName3` (hidden-dir path).
- **Dependencies**: Symlink handling in finder traversal, WebP support via Qt image plugins.
- **Integration role**: Helps ensure the scanner does not double-count/incorrectly include symlink aliases.
- **Risks**: If symlink filtering changes, counts can drift and hidden/alias semantics break.
- **Study notes**: Distinguish “real file under hidden dir” vs “visible symlink alias” when debugging count mismatches.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/BUG461940-2.webp`
- **Purpose**: Second WebP symlink regression fixture, including chained symlink behavior.
- **Important symbols/config**: Symlink points to another symlink under `.BUG460287`; canonical counted file is `defaultImageFileName4` (`.BUG460287/BUG461940.webp`).
- **Dependencies**: Symlink resolution policy, loop/chain safety in directory walkers, WebP decoder.
- **Integration role**: Guards against scanner regressions with indirect symlink chains.
- **Risks**: Recursive symlink-following bugs can cause duplicates, misses, or traversal loops.
- **Study notes**: Good candidate for adding explicit assertions about alias paths not appearing in results.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/symlinkshouldnotbefoundbythefinder.jpg`
- **Purpose**: Negative symlink fixture; name documents expected behavior.
- **Important symbols/config**: Explicitly called out in `test_imagefinder.cpp` comments as “ignored”; on disk links to `wallpaper.jpg.jpg`.
- **Dependencies**: Finder’s symlink exclusion logic.
- **Integration role**: Prevents regressions where symlinked duplicates inflate image set.
- **Risks**: Platform-dependent symlink support/permissions can affect reproducibility.
- **Study notes**: If this starts appearing in results, check `QDirIterator` flags and `QFileInfo::isSymLink` gating first.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/wallpaper.jpg.jpg`
- **Purpose**: Primary positive JPEG fixture; also tests double-extension naming.
- **Important symbols/config**: `defaultImageFileName1`; `ImageListModel` expects display basename `wallpaper.jpg` (not `wallpaper`).
- **Dependencies**: Finder/model/frontend tests, JPEG decoder, optional KExiv2 metadata path.
- **Integration role**: Baseline “known good” wallpaper used in discovery, model rows, add/remove, and QML frontend rendering tests.
- **Risks**: Filename parsing regressions around multi-dot names; metadata-dependent behavior differs when `HAVE_KExiv2` toggles.
- **Study notes**: This fixture anchors many tests; when failures fan out, validate this file/path and extension parsing first.

