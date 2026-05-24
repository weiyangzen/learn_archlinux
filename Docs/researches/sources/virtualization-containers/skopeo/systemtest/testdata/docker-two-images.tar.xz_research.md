# Research: sources/virtualization-containers/skopeo/systemtest/testdata/docker-two-images.tar.xz

Source group: `group-037226-8dad58364f59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/systemtest/testdata/docker-two-images.tar.xz`

- **Purpose**
  - Binary test fixture: a compressed Docker archive (`docker save`-style tar) used to validate `skopeo list-tags` against a local archive containing **two tags/images**.

- **Important symbols / configuration**
  - Archive format: `XZ` containing a tarball (~17.0 KiB uncompressed).
  - Top-level Docker archive metadata:
    - `manifest.json` with 2 entries:
      - `example.com/empty:latest` -> config `ec9293...json`, layer `9e7161.../layer.tar`
      - `example.com/empty/but:different` -> config `5a7ef1...json`, layer `ae5358.../layer.tar`, `Parent=sha256:ec9293...`
    - `repositories` maps:
      - `example.com/empty:latest` -> `9e7161...`
      - `example.com/empty/but:different` -> `ae5358...`
  - Layer linkage detail:
    - `ae5358.../layer.tar` is a **symlink** to `../9e7161.../layer.tar` (shared layer data).
  - Config JSONs indicate second image differs via env var (`different-image=1`) and an `empty_layer` history step.

- **Dependencies**
  - Consumed by Skopeo’s `docker-archive:` transport parser.
  - Referenced by BATS test: `systemtest/070-list-tags.bats:19-23`.
  - Tooling assumptions for maintainers: tar/xz handling and symlink preservation in fixture workflows.

- **Integration role**
  - Provides deterministic local input for `list-tags` test:
    - `run_skopeo list-tags docker-archive:$file_name`
    - Asserts both tags are discoverable from one archive file.

- **Risks**
  - Opaque binary fixture is hard to review in diffs; accidental regeneration can hide semantic changes.
  - Symlink-in-tar behavior can be platform/toolchain-sensitive.
  - Metadata is old (`docker_version: 1.13.1`, 2018); future parser changes might expose compatibility edge cases.
  - If repacked incorrectly, tag ordering/structure may drift and make tests flaky.

- **Study notes**
  - Fast inspection commands:
    - `file ...docker-two-images.tar.xz`
    - `xz -l ...docker-two-images.tar.xz`
    - `tar -tvJf ...docker-two-images.tar.xz`
    - `tar -xOJf ... manifest.json repositories <config>.json`
  - Key behavior under test is tag enumeration, not runtime execution of image contents.

