# Research: sources/desktop/gnome-shell/tools/toolbox/toolbox-sysext-install.sh

Source group: `group-010362-79ef61d94523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/tools/toolbox/README.md`
- **Purpose:** High-level operator guide for GNOME Shell toolbox workflows (create dev container, build/test/run shell, export sysext).
- **Important symbols/config:** Describes key scripts and major flags (`--builder`, `--sysext`, `--skip-mutter`), plus the `update-mutter` workflow expectation.
- **Dependencies:** Assumes Toolbox, Podman-backed containers, Meson projects, GNOME Builder integration, and host `systemd-sysext`.
- **Integration role:** Serves as the contract tying all helper scripts together; clarifies that mutter and gnome-shell must stay in sync.
- **Risks:** Documents a critical compatibility risk: sysext with only gnome-shell is likely broken without a recent-enough mutter.
- **Study notes:** Use this first to map the intended lifecycle, then inspect each script for exact behavior and safety boundaries.

## `sources/desktop/gnome-shell/tools/toolbox/create-toolbox.sh`
- **Purpose:** Provision a GNOME Shell development toolbox container from a project image and optionally bootstrap mutter/classic/builder/default config.
- **Important symbols/config:**  
  - `TOOLBOX_IMAGE`, `DEFAULT_NAME`, `CONFIG_FILE` (`~/.config/gnome-shell-toolbox-tools.conf` by default).  
  - Functions: `install_extra_packages`, `create_builder_config`, `setup_classic`, `set_default`.  
  - Options: `--version`, `--replace`, `--classic`, `--builder`, `--locales`, `--skip-mutter`, `--set-default`.
- **Dependencies:** `toolbox`, `podman`, `dnf` inside container, `realpath`, GNOME infra repos (`mutter` via `update-mutter`, shell extensions via `install-meson-project.sh`).
- **Integration role:** Entry point for establishing the container used by all other toolbox scripts; can also wire GNOME Builder runtime config (`.buildconfig`).
- **Risks:**  
  - Replacing container (`--replace`) is destructive.  
  - Writes `DEFAULT_TOOLBOX` config globally for later scripts.  
  - Appends to `.buildconfig` (duplicate sections possible across repeated runs).  
  - Uses unquoted variable expansions in several shell calls (word-splitting risk with unusual names/paths).
- **Study notes:** Validate how `update-mutter` is provided in the image and whether version tag (`main` vs stable) aligns with target branch policies.

## `sources/desktop/gnome-shell/tools/toolbox/meson-build.sh`
- **Purpose:** One-command Meson setup/compile/install/dist inside a selected toolbox.
- **Important symbols/config:**  
  - `DEFAULT_TOOLBOX` overridable via config file and `-t/--toolbox`.  
  - `find_toplevel` climbs to Meson project root by searching `meson.build` for `project`.  
  - Command builders: `setup_command`, `compile_command`, `install_command`, `dist_command`.  
  - `--sysext` installs to `/var/lib/extensions/$TOOLBOX` inside toolbox context.
- **Dependencies:** `toolbox`, Meson toolchain, optional `.gitlab-ci/install-common-dependencies.sh`, `sudo` for install stage.
- **Integration role:** Core build/install path used before running shell or exporting sysext.
- **Risks:**  
  - Command string assembled then passed to `sh -c`; fragile quoting if options contain spaces/shell-sensitive chars.  
  - Implicit `RECONFIGURE` mutation when `-D` flags are used on existing build dir can hide intent.  
  - Build dir is toolbox-scoped (`_build-$TOOLBOX`) but still local workspace state.
- **Study notes:** Check expected Meson version/features in toolbox image; confirm CI/local parity for `--dist` and sysext dependency installer script.

## `sources/desktop/gnome-shell/tools/toolbox/meson-test.sh`
- **Purpose:** Run Meson tests inside toolbox with convenient pass-through of common test controls.
- **Important symbols/config:**  
  - Uses same toolbox default/config pattern as build script.  
  - Accepts debug/list/filter/setup/wrapper/test-args and verbosity options; stores as `MESON_ARGS`.  
  - Build directory fixed to `_build-$TOOLBOX`.
- **Dependencies:** `toolbox`, Meson test harness, pre-existing build artifacts.
- **Integration role:** Standard test execution companion to `meson-build.sh`.
- **Risks:**  
  - Assumes build dir already exists/configured for selected toolbox.  
  - Argument forwarding via `${MESON_ARGS[*]}` can be sensitive to complex quoting in wrapper/test args.  
  - No explicit check for missing build dir before invocation.
- **Study notes:** Verify how projects in this repo encode suites/setups so wrapper flags map to real test targets.

## `sources/desktop/gnome-shell/tools/toolbox/run-gnome-shell.sh`
- **Purpose:** Launch GNOME Shell from toolbox in nested or tty/headless modes with development-focused toggles.
- **Important symbols/config:**  
  - Session decision helpers: `should_run_nested`, `has_devkit`, `has_nested`.  
  - Env/arg accumulators: `SHELL_ENV`, `SHELL_ARGS`.  
  - Options for classic/greeter/multi-monitor/headless/RTL/locale/debug/verbose/unsafe/force-animations/version.
- **Dependencies:** `toolbox`, `gnome-shell` in container, `dbus-run-session`, optional `gdb`, host locale database.
- **Integration role:** Main runtime wrapper after build/install, including environment normalization (`XDG_DATA_DIRS` workaround).
- **Risks:**  
  - Fails hard if mutter lacks required `--devkit`/`--nested` support.  
  - Locale resolution may produce empty `LANG` if no utf8 match.  
  - Debug/runtime behavior depends on host session type (`tty` vs graphical), affecting reproducibility.
- **Study notes:** Inspect current mutter build flags in toolbox image to predict whether nested path will be available.

## `sources/desktop/gnome-shell/tools/toolbox/toolbox-sysext-install.sh`
- **Purpose:** Extract toolbox-built extension tree and install/activate it on host as `systemd-sysext` (runtime or persistent).
- **Important symbols/config:**  
  - Paths: `HOME_SYSEXT_DIR`, `RUN_SYSEXT_DIR`, `VAR_SYSEXT_DIR`.  
  - Workflow funcs: `init_sysext`, `compile_schemas_command`, `relabel_command`, `install_command`, `sysext_merge_command`.  
  - Option `--persistent` switches install target from `/run/extensions` to `/var/lib/extensions`.
- **Dependencies:** `podman cp`, `sudo`, `systemctl`, `glib-compile-schemas`, optional SELinux tools (`selinuxenabled`, `setfiles`).
- **Integration role:** Bridge from container-built artifacts (`meson-build.sh --sysext`) to host-level activation for realistic runtime testing.
- **Risks:**  
  - Host-modifying root operations (`rm -fr`, copy/link under `/run` or `/var`, restart `systemd-sysext.service`).  
  - Command strings are dynamically composed for `sudo sh -c`; quoting/injection robustness is limited.  
  - Schema compilation and relabeling paths assume expected directory layout and SELinux policy files.
- **Study notes:** Validate host distro/version compatibility with toolbox base release before relying on sysext results.

