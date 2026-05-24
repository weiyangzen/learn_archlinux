# Research: sources/multimedia/sof/src/audio/rtnr/rtklib/tgl/CMakeLists.txt

Source group: `group-025792-04664270ed98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/rtnr/rtklib/tgl/CMakeLists.txt`

**Purpose**
- Declares four static libraries as build targets for the TGL RTNR Realtek library bundle.

**Important symbols/configuration**
- `sof_add_static_library(SOF_RTK_MA_API libSOF_RTK_MA_API.a)`
- `sof_add_static_library(Suite_MaLtFP libSuite_MaLtFP.a)`
- `sof_add_static_library(Preset libPreset.a)`
- `sof_add_static_library(utils libutils.a)`
- Uses SPDX header: `BSD-3-Clause`.

**Dependencies**
- Depends on the build-system macro/function `sof_add_static_library` being defined by the SOF build framework.
- Expects corresponding archive files (`.a`) to exist/provision correctly.

**Integration role**
- Acts as a thin registration layer so the SOF RTNR pipeline on TGL can link against prebuilt Realtek-related static archives.

**Risks**
- If archive files are missing, stale, or ABI-incompatible, build/link failures will occur.
- No version pinning or checksum validation here; correctness is external to this file.
- Minimal metadata means ownership/provenance of binaries is not visible in-source.

**Study notes**
- Trace where `sof_add_static_library` is implemented to understand how these archives are discovered/imported.
- Inspect higher-level CMake files to see which components consume these targets.
- Verify whether these `.a` files are checked into tree, generated, or supplied out-of-band.

---

### `sources/multimedia/sof/src/audio/rtnr/rtklib/tgl/README.txt`

**Purpose**
- Documents required placement of four static archive files in this directory.

**Important symbols/configuration**
- Required files listed explicitly:
  - `libSOF_RTK_MA_API.a`
  - `libSuite_MaLtFP.a`
  - `libPreset.a`
  - `libutils.a`

**Dependencies**
- Human/manual dependency: developers or packaging steps must place these binaries here before/for build.

**Integration role**
- Serves as the operational contract for satisfying binary prerequisites referenced by local `CMakeLists.txt`.

**Risks**
- Manual placement is error-prone (wrong version, wrong architecture, missing file).
- No guidance on source/version/license provenance in this README.
- Silent drift risk if README and actual build expectations diverge.

**Study notes**
- Look for CI/scripts that enforce presence/validation of these archives.
- Check repo docs or vendor integration notes for how these binaries are obtained and updated.

