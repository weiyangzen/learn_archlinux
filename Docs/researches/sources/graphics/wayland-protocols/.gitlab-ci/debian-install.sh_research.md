# Research: sources/graphics/wayland-protocols/.gitlab-ci/debian-install.sh

Source group: `group-022175-e4f650fd7504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland-protocols/.gitlab-ci/debian-install.sh`

- **Purpose**
  - CI bootstrap script that builds and installs Wayland (`1.25.0`) from source into the Debian-based CI environment, then refreshes dynamic linker paths so the installed libs are usable.

- **Important symbols / configuration**
  - `#!/bin/sh -eux`: fail-fast (`-e`), undefined command tracing (`-x`), and strict execution.
  - Comment contract: “bump `FDO_DISTRIBUTION_TAG` when editing this file” indicates CI image/cache invalidation coupling.
  - `git clone --branch 1.25.0 --depth=1 ...`: shallow clone pinned to a specific ref label.
  - `meson ... -Dtests=false -Ddocumentation=false`: speeds CI by skipping tests/docs for dependency build.
  - `ninja -j${FDO_CI_CONCURRENT:-4}`: parallelism controlled by `FDO_CI_CONCURRENT`, default `4`.
  - `echo "/usr/local/lib" >/etc/ld.so.conf.d/local.conf && ldconfig`: ensures runtime linker sees `/usr/local/lib`.

- **Dependencies**
  - External network access to `gitlab.freedesktop.org`.
  - Toolchain/runtime: `git`, `meson`, `ninja`, compiler toolchain, `ldconfig`, root privileges for install and `/etc` writes.

- **Integration role**
  - Provides a known Wayland version independent of distro package age, likely to satisfy build/runtime requirements of `wayland-protocols` CI jobs.

- **Risks**
  - Reliance on external clone during CI (availability/reproducibility risk).
  - Installing into `/usr/local` can shadow distro-provided libs.
  - Overwrites `/etc/ld.so.conf.d/local.conf` unconditionally.
  - Ref uses `--branch 1.25.0`; reproducibility depends on that ref remaining stable.

- **Study notes**
  - Trace where this script is invoked in GitLab CI YAML to confirm which jobs depend on this custom Wayland.
  - Verify what `FDO_DISTRIBUTION_TAG` maps to in CI config/image lifecycle.
  - Check whether downstream jobs require headers, runtime libs, or both from this install path.

