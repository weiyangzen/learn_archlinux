# Research: sources/graphics/wlroots/.builds/archlinux.yml

Source group: `group-022268-2ff49ed6b4ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/.builds/alpine.yml`

**Purpose**
- Defines an Alpine-based CI build for `wlroots` that validates core build/test flow, feature-minimal rebuild, `tinywl`, and API docs artifact generation (`public.zip`).

**Important symbols / configuration**
- `meson setup build --fatal-meson-warnings --default-library=both -Dauto_features=enabled -Dxcb-errors=disabled --buildtype=debugoptimized`
- Reconfigure pass: `-Dauto_features=disabled` to ensure minimal-feature build still compiles.
- Docs generation:
  - `gyosu` installed from `codeberg.org/emersion/gyosu@latest`
  - Uses `WLR_USE_UNSTABLE`, `wlr_*` / `WLR_*` export filters
  - Includes generated protocol headers from `wlroots/build/protocol/`
  - Emits `public/` then zips as `~/public.zip` (declared artifact: `public.zip`).

**Dependencies**
- Build/runtime stack: Meson/Ninja toolchain, Mesa/pixman/wayland/xwayland/vulkan/glslang/libinput/libxkbcommon/libdisplay-info/libliftoff/libseat/hwdata, XCB utility libs.
- Docs-specific deps: `go`, `zip`.
- Source fetched from upstream wlroots GitLab.

**Integration role**
- Cross-distro confidence lane emphasizing broad feature enablement, installation, tests, fallback build with features off, demo compositor build (`tinywl`), and public API docs output.

**Risks**
- `gyosu@latest` is floating and may cause nondeterministic failures.
- `include_dir="$(echo /usr/local/include/wlroots-*)"` assumes a single matching install path.
- Artifact path uses `~/public.zip` while artifact is listed as `public.zip`; depends on CI artifact collection behavior.

**Study notes**
- Good reference for wlroots API export/documentation pipeline and required include/protocol flags.
- `-Dxcb-errors=disabled` indicates optional handling for that dependency path.


### `sources/graphics/wlroots/.builds/archlinux.yml`

**Purpose**
- Arch CI lane validating dual-compiler builds (`gcc` + `clang`), sanitizer-enabled build/test, and a DRM smoke test with virtual KMS.

**Important symbols / configuration**
- GCC build: `--default-library=both -Dauto_features=enabled --prefix /usr -Db_sanitize=address,undefined`.
- Clang build: `-Dc_std=c11`.
- Test tasks include both normal tests and benchmarks: `meson test --benchmark --verbose`.
- Smoke-test env:
  - `WLR_BACKENDS=drm`
  - `WLR_RENDERER=pixman`
  - `WLR_DRM_DEVICES="$card"`
  - `UBSAN_OPTIONS=halt_on_error=1`
- Virtual GPU path: `modprobe vkms`, derive `/dev/dri/card*`, run `tinywl` via `seatd-launch`.

**Dependencies**
- Compiler/tooling: `clang`, `meson`.
- Graphics/input stack: mesa/pixman/wayland/libinput/libxkbcommon/libliftoff/libdisplay-info/xwayland/vulkan/glslang/hwdata/xcb-util-*.
- Session/device stack: `seatd`, kernel `vkms` module availability.

**Integration role**
- Stronger correctness lane than Alpine/FreeBSD by combining sanitizer instrumentation, compiler diversity, and backend smoke execution.

**Risks**
- Smoke test depends on kernel module and device permissions (`chmod ugo+rw`), potentially fragile in restricted runners.
- `seatd-launch` and `sudo -E` behavior can vary by CI environment.
- Benchmark tests may add runtime variance/noise.

**Study notes**
- Useful template for headless DRM compositor validation.
- Sanitizer+UBSAN halt setup is a key pattern for catching undefined behavior early.


### `sources/graphics/wlroots/.builds/freebsd.yml`

**Purpose**
- FreeBSD CI lane ensuring wlroots builds, installs, tests, and `tinywl` compiles under FreeBSD ports ecosystem.

**Important symbols / configuration**
- Meson setup: `--fatal-meson-warnings -Dauto_features=enabled -Dallocators=gbm`.
- Single build dir (`build`) with install and test steps.
- Explicit package names follow FreeBSD ports (`devel/...`, `graphics/...`, `x11/...`).

**Dependencies**
- FreeBSD equivalents for Linux-side deps: Wayland/X11/XCB/input/rendering/vulkan/lcms2/libliftoff/seatd/libdisplay-info/hwdata.
- `devel/libudev-devd` + `devel/evdev-proto` cover FreeBSD device/event compatibility needs.
- `devel/meson` implies Ninja per comment.

**Integration role**
- Platform portability lane verifying wlroots across non-Linux target with FreeBSD-specific allocator choice (`gbm`) and dependency mapping.

**Risks**
- FreeBSD package naming/version drift can break CI if ports change.
- `-Dallocators=gbm` narrows allocator path coverage versus other possible allocator configs.
- Installation step (`sudo ninja ... install`) assumes privilege model in runner remains stable.

**Study notes**
- Good map of wlroots dependency translation from Linux distros to FreeBSD ports.
- Highlights that allocator configuration is an explicit portability concern in this codebase.

