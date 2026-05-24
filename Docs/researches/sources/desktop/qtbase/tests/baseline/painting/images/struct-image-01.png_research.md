# Research: sources/desktop/qtbase/tests/baseline/painting/images/struct-image-01.png

Source group: `group-016854-6bd06cd03697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/baseline/painting/images/struct-image-01.png`

- **Purpose**
  - Baseline image asset in Qt painting test data; bundled into test/manual/benchmark resources.
  - Likely used as a “complex/real-world” PNG case (large payload, high entropy) alongside synthetic images.

- **Important symbols / configuration**
  - PNG metadata: `IHDR` = **240x150**, **8-bit RGBA**, non-interlaced.
  - Contains `gAMA` chunk (`0x0000B18F`, gamma 45455/100000).
  - Single large `IDAT` stream; no visible ancillary chunks like `pHYs`/`tIME` in header.
  - Size/hash: **63238 bytes**, SHA-256 `9f323d7985a5bce69d35843eacf06c3c4e32853477565710a06e46bdf4d7412c`.

- **Dependencies**
  - Included in resource lists via:
    - `tests/baseline/painting/CMakeLists.txt`
    - `tests/benchmarks/gui/painting/lancebench/CMakeLists.txt`
    - `tests/manual/lance/CMakeLists.txt`
  - Loaded through Qt resource system (`qt_internal_add_resource`), so runtime depends on resource packaging success.

- **Integration role**
  - Shared asset corpus across:
    - baseline painting tests,
    - painting benchmark (`lancebench`),
    - manual lance test app.
  - Acts as stable input for image decode/paint regression checks.

- **Risks**
  - Any pixel-level change can invalidate baseline comparisons and benchmark reproducibility.
  - `gAMA` presence makes this file sensitive to gamma/color-management behavior changes.
  - Resource-path or CMake list changes can silently break tests that expect it in the bundle.

- **Study notes**
  - If rendering diffs appear only on this file, investigate gamma handling and PNG decode path first.
  - Verify resource embedding before deeper debugging (this file is referenced from multiple targets).


### FILE: `sources/desktop/qtbase/tests/baseline/painting/images/zebra.png`

- **Purpose**
  - Baseline pattern image explicitly used by painting script tests for perspective/transform rendering.
  - Also reused in benchmark/manual resource bundles.

- **Important symbols / configuration**
  - PNG metadata: `IHDR` = **150x150**, **8-bit RGBA**, non-interlaced.
  - Ancillary chunks present: `bKGD`, `pHYs`, `tIME`.
  - Compressed content is very small/simple (426 bytes), indicating highly regular pixel structure.
  - Size/hash: **426 bytes**, SHA-256 `687edc9df6137778dbaf13e41de7054d50738e5eac07e9006badcfe536bca002`.

- **Dependencies**
  - Resource inclusion in the same three CMake targets as above.
  - Direct script dependency:
    - `tests/baseline/painting/scripts/perspectives2.qps`
      - `image_load zebra.png zebra_png`
      - `image_convertToFormat ... ARGB32_Premultiplied`
      - repeated `drawImage zebra ...` under many `rotate_y` transforms.

- **Integration role**
  - Core input for perspective/rotation paint-path verification in baseline script workflow.
  - Reused in benchmark/manual apps for comparable rendering behavior.

- **Risks**
  - Small visual edits can cause broad baseline churn because this image is drawn many times in one script.
  - Metadata/chunk normalization tools may rewrite `tIME`/ancillary chunks and create noisy diffs.
  - Format-conversion interactions (`ARGB32_Premultiplied`) can expose alpha/premultiplication regressions.

- **Study notes**
  - For perspective artifacts/regressions, start with `perspectives2.qps` + this file.
  - Keep this asset byte-stable unless intentionally updating expected baselines across all dependent targets.

