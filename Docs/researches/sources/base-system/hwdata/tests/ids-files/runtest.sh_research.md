# Research: sources/base-system/hwdata/tests/ids-files/runtest.sh

Source group: `group-003306-fe76883e92b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/hwdata/tests/ids-files/Makefile`
- **Purpose**: Defines build/run/cleanup flow for the `ids-files` sanity test and generates legacy RHTS metadata.
- **Important symbols/configuration**:
  - `TEST=/kernel/hwdata/Sanity/ids-files`, `TESTVERSION=1.0`
  - `FILES=$(METADATA) runtest.sh Makefile PURPOSE`
  - `run` target executes `./runtest.sh`
  - `build` makes `runtest.sh` executable and labels it with `chcon -t bin_t`
  - `$(METADATA)` target writes owner, requirements, duration (`TestTime: 5m`), component (`RunFor: hwdata`), etc., then runs `rhts-lint`
- **Dependencies**:
  - Includes `/usr/share/rhts/lib/rhts-make.include` (RHTS tooling)
  - Runtime requirements encoded in metadata: `hwdata`, `wget`
  - SELinux toolchain expectation (`chcon`)
- **Integration role**: Legacy Beaker/RHTS entrypoint that packages test metadata and standard targets for CI/lab execution.
- **Risks**:
  - Hard dependency on old RHTS include path; fragile outside that environment.
  - `chcon` may fail or be unnecessary in non-SELinux/minimal environments.
  - Metadata and FMF can drift over time if both are maintained manually.
- **Study notes**: This is transitional infrastructure: old RHTS metadata generation exists alongside newer `main.fmf`.

### FILE: `sources/base-system/hwdata/tests/ids-files/PURPOSE`
- **Purpose**: Human-readable one-paragraph test intent (“compare upstream ID files with our ID files”).
- **Important symbols/configuration**: No executable logic; includes description and author only.
- **Dependencies**: None directly.
- **Integration role**: Referenced by `Makefile` in `FILES`; likely consumed by legacy test packaging/documentation tooling.
- **Risks**: Easy to become stale relative to `main.fmf`/script behavior.
- **Study notes**: Minimal value technically, but useful provenance for older test systems.

### FILE: `sources/base-system/hwdata/tests/ids-files/main.fmf`
- **Purpose**: FMF metadata for modern test discovery/execution.
- **Important symbols/configuration**:
  - `test: ./runtest.sh`, `framework: beakerlib`
  - `component: [hwdata]`
  - `recommend: [hwdata, wget]`
  - `duration: 5m`
  - `extra-summary`/`extra-task` mirror legacy test path
- **Dependencies**:
  - Beakerlib-compatible runner
  - Package recommendations: `hwdata`, `wget`
- **Integration role**: Canonical metadata for FMF/tmt-style pipelines; bridges legacy naming via `extra-*` fields.
- **Risks**:
  - Package recommendation uses `wget`, while script conditionally expects `wget2` on Fedora >39.
  - Duplication with Makefile metadata can cause inconsistency.
- **Study notes**: This file is the modern counterpart to RHTS metadata and should stay aligned with runtime checks in `runtest.sh`.

### FILE: `sources/base-system/hwdata/tests/ids-files/runtest.sh`
- **Purpose**: Beakerlib test that downloads upstream `pci.ids`/`usb.ids` and compares them with installed hwdata copies.
- **Important symbols/configuration**:
  - `PACKAGE="hwdata"`, `HWDATA_DIR="/usr/share/hwdata"`
  - Upstream URLs:
    - PCI: `https://raw.githubusercontent.com/pciutils/pciids/master/pci.ids`
    - USB: `http://www.linux-usb.org/usb.ids`
  - Setup checks:
    - `rlAssertRpm hwdata`
    - Fedora conditional: `rlIsFedora ">39" && rlAssertRpm wget2 || rlAssertRpm wget`
    - asserts local files exist
  - Test logic:
    - `wget -q -t 4 ...`
    - line-count and overlap/diff counts via `wc -l` and `comm`
  - Cleanup removes downloaded files.
- **Dependencies**:
  - `/usr/share/beakerlib/beakerlib.sh`
  - External network access to upstream ID sources
  - Core tools: `wget`/`wget2`, `wc`, `comm`, shell utilities
- **Integration role**: Sanity/observability test for data divergence between packaged hwdata and upstream registries.
- **Risks**:
  - Uses `comm` without sorting inputs; correctness depends on both files already being lexicographically sorted.
  - USB URL is plain HTTP (integrity/availability concerns).
  - Script only prints differences; no explicit threshold/fail condition for divergence.
  - Network flakiness can cause false failures despite retries (`-t 4`).
- **Study notes**:
  - Test primarily verifies fetchability and provides diff metrics, not strict synchronization policy.
  - Fedora version branch indicates distro-specific downloader packaging drift (`wget` vs `wget2`).

