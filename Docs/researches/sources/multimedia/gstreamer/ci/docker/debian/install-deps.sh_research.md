# Research: sources/multimedia/gstreamer/ci/docker/debian/install-deps.sh

Source group: `group-023695-aa1caa521e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/ci/docker/debian/deps.txt`
- **Purpose:** Canonical Debian package manifest for the GStreamer CI Docker image; installs compilers, build tooling, test tooling, docs generators, and a very broad set of codec/media/GUI/network development libraries.
- **Important symbols/configuration:** Plain newline-separated apt package names consumed by `apt install $(<.../deps.txt)`. No version pinning, so package versions come from the base distro repos.
- **Dependencies:**  
  - Toolchain/build: `gcc`, `g++`, `clang`, `cmake`, `ninja-build`, `make`, `bison`, `flex`, `nasm`, `yasm`, `ccache`, `llvm-dev`.  
  - Multimedia stack breadth: FFmpeg libs, VA/V4L, X11/Wayland, OpenGL/Vulkan, many codecs (`x264`, `x265`, `aom`, `dav1d`-adjacent via svt packages, `opus`, `vorbis`, etc.).  
  - Bindings/runtime ecosystems: Python dev packages, Mono packages, Qt/GTK packages, Rust later handled separately.
- **Integration role:** Defines CI feature surface; if a plugin or test target needs a system lib, it is enabled/disabled primarily by this file.
- **Risks:** Non-reproducibility from unpinned package versions; very large dependency set increases image size/build time and breakage surface; duplicate entry `libqrencode-dev`; package availability may vary across Debian releases.
- **Study notes:** Group packages by subsystem and map to GStreamer modules/plugins to identify minimal vs full CI profiles.

### `sources/multimedia/gstreamer/ci/docker/debian/install-deps.sh`
- **Purpose:** Performs system update/upgrade, installs all Debian deps, removes distro Rust toolchain, installs Python build/docs tools, then cleans apt cache.
- **Important symbols/configuration:**  
  - `set -eux`: fail-fast + command trace.  
  - `apt full-upgrade -y`: allows package replacement/removal during image prep.  
  - `sudo apt install -y $(<./ci/docker/debian/deps.txt)`: manifest-driven install.  
  - `pip3 install --break-system-packages meson==1.9.0 hotdoc python-gitlab tomli junitparser`.
- **Dependencies:** Requires `sudo`, apt repositories, `create-pip-config.sh`, and network access to PyPI.
- **Integration role:** Core provisioning step run as non-root CI user from `prepare.sh`; establishes build/test tool versions used by pipelines.
- **Risks:** `full-upgrade` and mostly unpinned pip packages can introduce drift; `--break-system-packages` bypasses distro Python safety; removing `rustc cargo` assumes later Rust install always succeeds.
- **Study notes:** Check `create-pip-config.sh` and Rust installer flow to confirm deterministic mirrors, caching, and version control.

### `sources/multimedia/gstreamer/ci/docker/debian/prepare.sh`
- **Purpose:** Top-level Debian container bootstrap script: installs minimal admin tools, creates CI user/identifier, runs dependency and Rust setup under that user, configures git identity/safe dir, seeds subproject cache, then prunes caches.
- **Important symbols/configuration:**  
  - `set -eux` for strict execution.  
  - `sudo -u containeruser ...` enforces non-root setup for most build tooling.  
  - Git config: email/name plus `safe.directory /tmp/clone` for CI checkout path.
- **Dependencies:** Calls internal helpers: `create-container-user.sh`, `create-ci-identifier.sh`, `install-deps.sh`, `install-rust.sh`, `create-subprojects-cache.sh`.
- **Integration role:** Entry-point orchestration script for Debian CI image readiness; composes lower-level scripts into final runnable environment.
- **Risks:** Assumes helper scripts and `containeruser` behavior remain stable; hardcoded `/tmp/clone` path may miss other checkout locations; aggressive cache cleanup (`/root`, user cache, `.npm`) could remove useful diagnostics if run outside intended container lifecycle.
- **Study notes:** Inspect helper scripts to verify user permissions, Rust version pinning, and subprojects cache semantics; confirm why `/tmp/clone` is the only git safe directory needed.

