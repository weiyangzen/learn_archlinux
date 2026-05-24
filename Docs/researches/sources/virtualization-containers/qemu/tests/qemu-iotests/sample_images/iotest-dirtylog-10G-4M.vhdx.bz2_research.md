# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/iotest-dirtylog-10G-4M.vhdx.bz2

Source group: `group-036886-dfa0a0c496e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/README`
- **Purpose:** Policy for this fixture directory: keep small, compatibility-focused sample images, preferably created by each format’s native ecosystem tool (not QEMU).
- **Important config/symbols:** Requires `.bz2` compression for added samples.
- **Dependencies:** Consumed through `bzcat`/Python `bz2` paths in iotests helpers.
- **Integration role:** Governs curation quality for cross-implementation compatibility regressions.
- **Risks:** If contributors violate “native-tool origin,” tests may stop covering real-world interoperability.
- **Study notes:** Cross-check additions against test references and provenance docs at review time.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/afl5.img.bz2`
- **Purpose:** Malformed VPC sample for robustness testing.
- **Important symbols/configuration:** Filename maps to AFL-derived corpus style; expected to trigger header/table bound checks.
- **Dependencies:** Decompressed via `_use_sample_img`.
- **Integration role:** Used in test `135` to verify rejection of oversized “Max Table Entries”.
- **Risks:** Opaque binary fixture; accidental replacement can weaken parser hardening coverage.
- **Study notes:** Keep aligned with expected error text in `135.out`.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/afl9.vmdk.bz2`
- **Purpose:** Malformed/edge VMDK sample stressing metadata sizing.
- **Important symbols/configuration:** Expected “L1 size too big” failure path.
- **Dependencies:** `_use_sample_img`, VMDK driver.
- **Integration role:** Used in test `059` (“afl image with a very large capacity”).
- **Risks:** Error signatures can shift with parser changes, causing brittle output checks.
- **Study notes:** Validate both failure mode and resource behavior (no excessive allocation).

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/d2v-zerofilled.vhd.bz2`
- **Purpose:** VHD sample attributed to d2v creator profile for size-calculation behavior.
- **Important symbols/configuration:** Exercises VPC `force_size_calc` modes (`current_size`, `chs`) vs autodetect.
- **Dependencies:** VPC driver + `qemu-img map`.
- **Integration role:** Used in test `146` creator detection/override matrix.
- **Risks:** Creator-specific heuristics are subtle; fixture drift breaks intended branch coverage.
- **Study notes:** Compare map output across calc modes when updating VPC logic.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/empty.bochs.bz2`
- **Purpose:** Baseline valid Bochs image used as mutation seed for header validation tests.
- **Important symbols/configuration:** Offsets patched in tests (`catalog_size`, `extent_size`, `disk_size`).
- **Dependencies:** Bochs driver, `poke_file`, `_use_sample_img`.
- **Integration role:** Core to tests `078`, `113`, and raw-probing protection in `109`.
- **Risks:** If base image stops being minimally valid, mutation tests lose precision.
- **Study notes:** Preserve exact header layout expected by offset-based pokes.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/grub_mbr.raw.bz2`
- **Purpose:** Legitimate MBR-bearing raw sample (negative control for raw probing).
- **Important symbols/configuration:** Should be accepted as raw even when header probing safeguards are active.
- **Dependencies:** `bzcat`, mirror/write path in QEMU block layer tests.
- **Integration role:** Used in test `109` “Write legitimate MBR into raw”.
- **Risks:** If content ceases to look like legitimate MBR, false failures in raw-probe logic.
- **Study notes:** Keep as “known-good raw signature” counterpart to foreign-format headers.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/hyperv2012r2-dynamic.vhd.bz2`
- **Purpose:** Hyper-V-created dynamic VHD sample.
- **Important symbols/configuration:** Tests creator autodetect and forced size-calculation overrides.
- **Dependencies:** VPC driver + `qemu-img map`.
- **Integration role:** Used in test `146` (“Hyper-V Autodetect/current_size/chs”).
- **Risks:** Hyper-V format nuances may differ from QEMU-created VHDs; fixture is interoperability anchor.
- **Study notes:** Re-verify after changes to VPC geometry/size inference logic.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/iotest-dirtylog-10G-4M.vhdx.bz2`
- **Purpose:** VHDX with un-replayed dirty journal/log to test replay semantics.
- **Important symbols/configuration:** 10G dynamic, 4M block, one pending log sector (per test comments).
- **Dependencies:** VHDX driver, `qemu-io`, `qemu-img check -r all`.
- **Integration role:** Central fixture for test `070`; also used in `109` raw-probing guard test.
- **Risks:** Any accidental “cleaning” of log invalidates replay-path coverage.
- **Study notes:** Preserve read-only-open failure before replay and success after replay.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/iotest-dynamic-1G.vhdx.bz2`
- **Purpose:** Hyper-V-compatible dynamic VHDX with known data patterns.
- **Important symbols/configuration:** Pattern regions validated in test `064` (`0xa5`, `0x96`, zeroed ranges, then write checks).
- **Dependencies:** VHDX driver + `qemu-io`.
- **Integration role:** Functional read/write correctness fixture for VHDX.
- **Risks:** Pattern map mismatch causes noisy failures unrelated to parser correctness.
- **Study notes:** Treat as golden data-layout sample; avoid regenerating without updating expected pattern checks.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/iotest-version3.vmdk.bz2`
- **Purpose:** VMDK version 3 sample for compatibility.
- **Important symbols/configuration:** Used for repeated offset/pattern reads in `059`.
- **Dependencies:** VMDK driver, `_use_sample_img`, `qemu-io`.
- **Integration role:** Validates legacy/variant VMDK read-path behavior.
- **Risks:** Opaque binary; if replaced with non-v3 content, test intent is silently lost.
- **Study notes:** Keep metadata version and payload layout stable.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/parallels-v1.bz2`
- **Purpose:** Parallels v1 sample for valid-read plus corruption mutation tests.
- **Important symbols/configuration:** Header fields mutated in `076` (`tracks`, `catalog_entries`, `nb_sectors`).
- **Dependencies:** Parallels driver, `poke_file`.
- **Integration role:** Used in `076`; also used in `109` as foreign-header raw-probing blocker.
- **Risks:** Base validity is required for mutation deltas to be meaningful.
- **Study notes:** Maintain as minimal valid v1 baseline.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/parallels-v2.bz2`
- **Purpose:** Parallels v2 sample for valid read/write behavior.
- **Important symbols/configuration:** Test `076` writes/readbacks specific 1K ranges and expects zeroed neighbors.
- **Dependencies:** Parallels driver + `qemu-io`.
- **Integration role:** Confirms functional I/O on v2 format path.
- **Risks:** If sample sparsity/initial data changes, write/read assertions may become unstable.
- **Study notes:** Keep deterministic data map around written offsets.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/parallels-with-bitmap.bz2`
- **Purpose:** Parallels image containing a dirty bitmap for export/read tests.
- **Important symbols/configuration:** Expected bitmap UUID is hardcoded in Python test.
- **Dependencies:** `iotests.unarchive_sample_image`, `qemu-nbd --bitmap`, `qemu-img map`.
- **Integration role:** Used by `tests/parallels-read-bitmap` to verify dirty-cluster reporting.
- **Risks:** Bitmap UUID/content drift will break test semantics immediately.
- **Study notes:** Regenerate only with synchronized update to test UUID and expected cluster ranges.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/parallels-with-bitmap.sh`
- **Purpose:** Fixture-generation script for `parallels-with-bitmap.bz2`.
- **Important symbols/configuration:**  
  - `CT`, `DIR`, `IMG`, `XML`, `TARGET` path variables  
  - uses `prlctl`, `ploop`, `qemu-img`, `dd`, `bzip2`  
  - writes zeroes at specific cluster-aligned offsets before unmount.
- **Dependencies:** Virtuozzo/Parallels host tooling and Linux block device access.
- **Integration role:** Documents reproducible provenance for bitmap fixture.
- **Risks:** Highly environment-specific; running on non-Virtuozzo hosts will fail.
- **Study notes:** Treat as provenance script, not CI script; keep tool/version assumptions documented.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/simple-dmg.dmg.bz2`
- **Purpose:** Small DMG sample for conversion sanity.
- **Important symbols/configuration:** Used only for `qemu-img convert -f dmg -O raw`.
- **Dependencies:** DMG driver + `qemu-img`.
- **Integration role:** Test `239` ensures basic DMG-to-raw conversion works.
- **Risks:** If sample includes unsupported DMG features, test may fail for wrong reason.
- **Study notes:** Keep sample “simple” to isolate base decode path coverage.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/simple-pattern.cloop.bz2`
- **Purpose:** Valid cloop sample and mutation seed for cloop header/input validation.
- **Important symbols/configuration:** Tests mutate `block_size`, `n_blocks`, and offset table fields in `075`.
- **Dependencies:** Cloop driver, `poke_file`, `_use_sample_img`.
- **Integration role:** Used heavily in `075` and as foreign-header raw-probing sample in `109`.
- **Risks:** Header layout assumptions are strict; changes can invalidate many targeted negative tests.
- **Study notes:** Preserve exact offset contract used by `075`.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/test-disk2vhd.vhdx.bz2`
- **Purpose:** VHDX sample created by Sysinternals Disk2VHD tool.
- **Important symbols/configuration:** Open/identify compatibility check fixture.
- **Dependencies:** VHDX driver + `_img_info`.
- **Integration role:** Used in `070` to verify non-QEMU producer compatibility.
- **Risks:** Replacing with QEMU-generated image would remove third-party interoperability signal.
- **Study notes:** Keep provenance explicit in commit notes when updating.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/sample_images/virtualpc-dynamic.vhd.bz2`
- **Purpose:** Virtual PC-created dynamic VHD sample.
- **Important symbols/configuration:** Used for autodetect and `force_size_calc` branch comparison.
- **Dependencies:** VPC driver + `qemu-img map`.
- **Integration role:** First fixture in test `146` creator-detection matrix.
- **Risks:** Creator-signature heuristics are format-fragile; fixture integrity is key.
- **Study notes:** Pair analysis with `hyperv2012r2` and `d2v` fixtures to cover creator variance.

