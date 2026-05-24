# Research: sources/base-system/systemd/src/kernel-install/90-loaderentry.install.in

Source group: `group-008682-ec29bd4e5d51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/kernel-install/50-depmod.install`
- **Purpose:** `kernel-install` plugin that maintains module dependency metadata in `/lib/modules/$KERNEL_VERSION` on `add`/`remove`.
- **Important symbols/config:** Reads positional args `COMMAND`, `KERNEL_VERSION`; checks `KERNEL_INSTALL_VERBOSE`; uses `KERNEL_INSTALL_BOOT_ENTRY_TYPE` to avoid deleting shared dep files when multiple boot entry types may still reference the same modules tree.
- **Dependencies:** External `depmod`, `rm`; writable `/lib/modules`.
- **Integration role:** Runs as an install.d hook. On `add`, executes `depmod -a $KERNEL_VERSION`. On `remove`, deletes generated `modules.*` index files only when safe.
- **Risks:** Safety hinges on `/lib/modules/$KERNEL_VERSION/kernel` existence and `BOOT_ENTRY_TYPE` heuristics; incorrect environment/setup could leave stale metadata or skip cleanup.
- **Study notes:** Minimal, fail-fast script (`set -e`, `exec`); plugin is intentionally no-op for unknown commands and non-writable module trees.

## `sources/base-system/systemd/src/kernel-install/60-ukify.install.in`
- **Purpose:** Python `kernel-install` plugin that builds a UKI via `ukify` during `add`.
- **Important symbols/config:**  
  `we_are_wanted()` gates execution by `KERNEL_INSTALL_IMAGE_TYPE`, `KERNEL_INSTALL_LAYOUT=uki`, `KERNEL_INSTALL_UKI_GENERATOR=ukify`; mandatory env vars include `KERNEL_INSTALL_STAGING_AREA`, `KERNEL_INSTALL_ENTRY_TOKEN`, `KERNEL_INSTALL_MACHINE_ID`.  
  Config discovery via `input_file_location()` (`KERNEL_INSTALL_CONF_ROOT` override) for `uki.conf`, `cmdline`, `devicetree`.
- **Dependencies:** Python runtime, `ukify` (path from `KERNEL_INSTALL_UKIFY` or `which('ukify')`), filesystem config files, `/proc/cmdline`.
- **Integration role:** Creates `staging_area/uki.efi` (name expected by `90-uki-copy.install`), assembles initrd order (`microcode*`, CLI initrds, staged `initrd*`), injects machine-id cmdline when token==machine-id, optionally sets custom stub via `KERNEL_INSTALL_BOOT_STUB`.
- **Risks:** Uses dynamic `exec` to load ukify module path; behavior can diverge if referenced ukify API changes. Cmdline is force-set from plugin logic (commented TODO acknowledges this), potentially overriding config expectations.
- **Study notes:** Devicetree resolution is explicitly kept in sync with `90-loaderentry.install`; this file is a Jinja template (`{{PROJECT_VERSION}}`, `{{VERSION_TAG}}`).

## `sources/base-system/systemd/src/kernel-install/90-loaderentry.install.in`
- **Purpose:** Shell plugin for BLS Type#1 entries: copies kernel/initrds/devicetree into entry dir and writes `loader/entries/*.conf`.
- **Important symbols/config:**  
  Requires `KERNEL_INSTALL_LAYOUT=bls`; consumes `KERNEL_INSTALL_MACHINE_ID`, `KERNEL_INSTALL_ENTRY_TOKEN`, `KERNEL_INSTALL_BOOT_ROOT`, `KERNEL_INSTALL_STAGING_AREA`, optional `KERNEL_INSTALL_CONF_ROOT`, `KERNEL_INSTALL_BOOT_ENTRY_TYPE`.  
  Boot options sourced from `cmdline` files or filtered `/proc/cmdline`; boot counting from `tries` file.
- **Dependencies:** `install`, `grep`, `tr`, `systemd-detect-virt`, `stat`, `rm`, standard shell utils; `os-release` metadata for title/sort-key.
- **Integration role:** Handles `add` and `remove` for BLS flow; supports boot-counted filename suffix (`+N.conf`), fallback initrd discovery, and optional machine-id line in entry.
- **Risks:** String-heavy shell logic around path/mount rewriting (`BOOT_MNT`) and glob handling can be brittle. Misconfigured `tries` or missing device tree blobs hard-fail install.
- **Study notes:** Shares command-line/machine-id and devicetree semantics with `60-ukify.install` for consistency across BLS and UKI generation paths.

## `sources/base-system/systemd/src/kernel-install/90-uki-copy.install`
- **Purpose:** Shell plugin for UKI layout: installs/removes `.efi` UKI artifacts under `$BOOT_ROOT/EFI/Linux`.
- **Important symbols/config:**  
  Active only when `KERNEL_INSTALL_LAYOUT=uki`; uses `KERNEL_INSTALL_ENTRY_TOKEN`, `KERNEL_VERSION`, `KERNEL_INSTALL_STAGING_AREA`, optional boot counting from `tries`.  
  Prefers staged `uki.efi`; otherwise accepts CLI `$KERNEL_IMAGE` only if `.efi` suffix.
- **Dependencies:** `install`, `rm`, `mkdir`, shell globbing; optional `.extra.d` payload dirs.
- **Integration role:** Finalizes UKI output location and naming conventions (`$ENTRY_TOKEN-$KERNEL_VERSION[+tries].efi`) expected by systemd boot tooling.
- **Risks:** Cleanup and install patterns are glob-based; wrong token/version patterns could remove or miss expected files. Requires strict extension check for fallback UKI input.
- **Study notes:** Explicitly avoids removing UKI artifacts when removing only type1 entries (`KERNEL_INSTALL_BOOT_ENTRY_TYPE=type1`).

## `sources/base-system/systemd/src/kernel-install/install.conf`
- **Purpose:** Default/sample config file documenting supported `kernel-install` settings.
- **Important symbols/config:** Commented keys: `layout=`, `initrd_generator=`, `uki_generator=`.
- **Dependencies:** Parsed by `load_kernel_install_conf_at()` in `kernel-install.c`.
- **Integration role:** Baseline admin configuration source, overridden by environment and other mechanisms depending on precedence in C logic.
- **Risks:** Sparse file; users may assume defaults not explicitly written.
- **Study notes:** Real behavior is defined in C precedence logic, not this file alone.

## `sources/base-system/systemd/src/kernel-install/kernel-install.c`
- **Purpose:** Main `kernel-install` executable implementing verbs (`add`, `add-all`, `remove`, `inspect`, `list`) and plugin orchestration.
- **Important symbols/config:**  
  `Context` struct centralizes resolved runtime state (machine-id, layout, boot root, token, kernel/initrds, plugin argv/env).  
  Layout enum supports `auto|uki|bls|other`; boot entry type/token parsing via CLI options.  
  Environment exported to plugins includes `KERNEL_INSTALL_*` fields (layout, machine-id, entry token, boot root, staging area, generators, image type, verbosity).
- **Dependencies:** Many systemd internal libs (`find-esp`, `bootspec`, `kernel-image`, `exec-util`, etc.), filesystem probing, optional image mounting for `--image`.
- **Integration role:**  
  1) Resolve configuration/env/machine info/machine-id,  
  2) auto-detect boot root and layout,  
  3) discover `.install` plugins,  
  4) build staging area + plugin args/env,  
  5) execute plugins in order with `EXEC_DIR_SKIP_REMAINING` semantics.
- **Risks:** Complex precedence and autodetection paths can produce non-obvious behavior (e.g., layout auto-resolution from `entries.srel` or token directory existence). Plugin behavior/exit codes directly shape success/failure.
- **Study notes:** Key flow functions: `context_setup()` → `context_prepare_execution()` → `context_execute()`. `inspect` exposes computed state and is the best entry point for understanding effective config.

## `sources/base-system/systemd/src/kernel-install/meson.build`
- **Purpose:** Build/install wiring for `kernel-install` binary and plugin scripts.
- **Important symbols/config:** `want_kernel_install`, `want_ukify`; Jinja generation targets for `60-ukify.install` and `90-loaderentry.install`; installs static scripts (`50-depmod.install`, `90-uki-copy.install`) and config templates.
- **Dependencies:** Meson, `jinja2_cmdline`, build options (`ENABLE_KERNEL_INSTALL`, `want_ukify`).
- **Integration role:** Controls which plugins/config files are shipped and executable, including conditional UKI support.
- **Risks:** Feature-flag combinations can silently omit expected plugins (`ukify` path especially).
- **Study notes:** `install.conf` always installed when kernel-install enabled; `uki.conf` only when UKI support enabled.

## `sources/base-system/systemd/src/kernel-install/test-kernel-install.sh`
- **Purpose:** End-to-end regression test script for `kernel-install` plugin ecosystem and key CLI behaviors.
- **Important symbols/config:** Sets controlled env (`KERNEL_INSTALL_CONF_ROOT`, `KERNEL_INSTALL_PLUGINS`, `BOOT_ROOT`, `MACHINE_ID`, `KERNEL_INSTALL_READ_MACHINE_INFO=no`, etc.); tests add/remove, installkernel compatibility, tries/boot counting, UKI generation/copy, `--make-entry-directory`, `--entry-token`, JSON inspect, and plugin failure propagation.
- **Dependencies:** Bash, temp dirs, built binaries/scripts, optional `bootctl` and `ukify`.
- **Integration role:** Verifies real plugin chaining contract and environment propagation from C binary to shell/python plugins.
- **Risks:** Assumes host capabilities for optional checks; environment-heavy tests may mask issues if run outside expected build/test harness.
- **Study notes:** Especially useful for precedence and behavioral edge cases (extra remove args, plugin exit `77` skip semantics, non-77 failure propagation).

## `sources/base-system/systemd/src/kernel-install/uki.conf`
- **Purpose:** Sample/default `ukify` configuration for UKI build options.
- **Important symbols/config:** Commented `[UKI]` and `[PCRSignature:*]` keys (initrd/microcode/splash/signing/PCR settings); documentation notes activation conditions (`layout=uki`, `uki_generator=ukify`, conf root overrides).
- **Dependencies:** Consumed by ukify plugin path in `60-ukify.install`.
- **Integration role:** Optional policy/config input layered into UKI build step before copy/install.
- **Risks:** Misconfiguration of signing/PCR keys can break secure boot or measured boot workflows; file may be installed but ignored when layout/generator gate doesn’t match.
- **Study notes:** Serves as contract for what `ukify.apply_config()` can inject into generated `uki.efi`.

