# Research: sources/gaming/gamescope/tools/build_and_install_on_steamos_device_remote.sh

Source group: `group-017885-f2bb1dc1784f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/tools/build_and_install_on_steamos_device_local.sh`
- **Purpose:** Build gamescope locally on a SteamOS device, then install the built binary into `/usr/bin`.
- **Important symbols/configuration:** Sources `steamos_common_local.sh`; runs `./build_on_steamos_device_local.sh`; installs `build.local/src/gamescope`; toggles SteamVR session with `steamvr stop/start`; disables readonly root via `steamos-readonly disable`.
- **Dependencies:** `bash`, `meson` (via called script), `sudo`, `steamvr`, `steamos-readonly`, `cp`.
- **Integration role:** Final local deploy step in the dev loop; used directly and by remote wrapper.
- **Risks:** Copies only executable (no broader install artifacts); does not re-enable readonly mode; assumes `build.local/src/gamescope` exists; service interruption during stop/start.
- **Study notes:** Explicitly avoids `meson install` to skip unwanted headers/files.

### FILE: `sources/gaming/gamescope/tools/build_and_install_on_steamos_device_remote.sh`
- **Purpose:** Remote orchestrator: sync repo to device and trigger local build+install remotely.
- **Important symbols/configuration:** Sources `steamos_common_remote.sh`; uses `STEAMOS_DEVICE_IP`; runs remote `/home/steamos/gamescope_local/tools/build_and_install_on_steamos_device_local.sh`.
- **Dependencies:** `ssh`, `rsync` (via copy script), `sshpass`/password helper.
- **Integration role:** Entry point for developing from another machine against SteamOS target hardware.
- **Risks:** Password passed on command line to remote script; remote path is hardcoded; depends on successful sync each run.
- **Study notes:** Thin wrapper that composes copy + remote execution.

### FILE: `sources/gaming/gamescope/tools/build_on_steamos_device_local.sh`
- **Purpose:** Configure and compile gamescope on-device.
- **Important symbols/configuration:** `meson setup build.local --prefix=/usr -Denable_tests=false`; `meson compile -C build.local`.
- **Dependencies:** `meson`, toolchain required by gamescope.
- **Integration role:** Shared build stage used before install.
- **Risks:** Re-running `meson setup` without `--reconfigure` can be brittle if options/state drift; fixed build dir name `build.local`.
- **Study notes:** Separates build from install, enabling reuse by multiple workflows.

### FILE: `sources/gaming/gamescope/tools/copy_to_steamos_device_rsync.sh`
- **Purpose:** Sync local repo to remote SteamOS device.
- **Important symbols/configuration:** `rsync -rzah --info=progress2`; excludes `/build*` and `.git`; destination `/home/steamos/gamescope_local`.
- **Dependencies:** `rsync`, `ssh`/`sshpass` helper.
- **Integration role:** Common pre-step for all remote actions.
- **Risks:** Exclusion may miss needed generated assets if workflow relies on them; hardcoded remote destination.
- **Study notes:** Uses archive+compression to preserve metadata and reduce transfer size.

### FILE: `sources/gaming/gamescope/tools/reset_to_system_gamescope_local.sh`
- **Purpose:** Revert local device to distro-provided gamescope package.
- **Important symbols/configuration:** `steamvr stop/start`; `steamos-readonly disable`; `pacman -Sy --noconfirm gamescope`.
- **Dependencies:** `steamvr`, `pacman`, `sudo`, `steamos-readonly`.
- **Integration role:** Recovery/rollback path after testing custom builds.
- **Risks:** `pacman -Sy` can create partial-upgrade risk; no readonly re-enable; service interruption.
- **Study notes:** Simple rollback mechanism relying on package manager state.

### FILE: `sources/gaming/gamescope/tools/reset_to_system_gamescope_remote.sh`
- **Purpose:** Remote rollback orchestrator.
- **Important symbols/configuration:** Syncs repo, then remote-executes `reset_to_system_gamescope_local.sh`.
- **Dependencies:** `ssh`, `rsync`, password helper.
- **Integration role:** Remote equivalent of local rollback, consistent with build/install remote pattern.
- **Risks:** Same password exposure/hardcoded path concerns as other remote wrappers.
- **Study notes:** Keeps remote flow symmetric with build/deploy tooling.

### FILE: `sources/gaming/gamescope/tools/steamos_common_local.sh`
- **Purpose:** Shared local bootstrap: argument parsing, session mode detection, working-directory normalization, sudo helper setup.
- **Important symbols/configuration:** Exports `STEAMOS_VR_SESSION`, `STEAMOS_USER_PASSWORD`, `script`; `pushd` into tools dir; sources `steamos_password_helpers.sh`.
- **Dependencies:** `readlink`, `bash`, local filesystem layout.
- **Integration role:** Foundational include for local scripts.
- **Risks:** Session detection via `/usr/bin/steamvr` presence is heuristic; global `export script` is generic naming; relies on caller behavior with positional args.
- **Study notes:** Centralizes common environment shaping to reduce script duplication.

### FILE: `sources/gaming/gamescope/tools/steamos_common_remote.sh`
- **Purpose:** Shared remote bootstrap: target IP/password parsing, cwd normalization, helper setup.
- **Important symbols/configuration:** Requires `<target_device>`; exports `STEAMOS_DEVICE_IP`, `STEAMOS_USER_PASSWORD`, `script`; sources password helpers.
- **Dependencies:** `readlink`, `bash`.
- **Integration role:** Foundational include for all remote wrappers.
- **Risks:** Minimal validation of IP/host format; same generic exported `script` name.
- **Study notes:** Mirrors local common script for predictable interface.

### FILE: `sources/gaming/gamescope/tools/steamos_password_helpers.sh`
- **Purpose:** Provide helper wrappers for privileged and password-assisted commands.
- **Important symbols/configuration:** `envsudo()` pipes password into `sudo -S`; `envsshpass()` uses `sshpass -p`.
- **Dependencies:** `sudo`; `sshpass` for passworded remote operations.
- **Integration role:** Security/convenience abstraction used by local and remote scripts.
- **Risks:** `envsshpass` fallback branch calls `sudo "$@"` instead of plain command execution, likely incorrect for passwordless SSH/rsync usage; password may leak via process args/environment.
- **Study notes:** This helper is a critical point for behavior correctness across all remote flows.

### FILE: `sources/gaming/gamescope/tools/steamos_sessionctl_local.sh`
- **Purpose:** Start/stop/restart local graphical/VR session using one verb.
- **Important symbols/configuration:** Args `<verb> [device_password]`; `SESSION_VERB`; if VR session then `steamvr "$SESSION_VERB"` else `systemctl "$SESSION_VERB" sddm`.
- **Dependencies:** `steamvr` or `systemctl`, `sudo` helper.
- **Integration role:** Session lifecycle control abstraction used directly and via remote wrapper.
- **Risks:** No verb allowlist (bad verb fails at runtime); behavior depends on heuristic `STEAMOS_VR_SESSION`.
- **Study notes:** Bridges two session-management models behind a unified CLI.

### FILE: `sources/gaming/gamescope/tools/steamos_sessionctl_remote.sh`
- **Purpose:** Remote session lifecycle control.
- **Important symbols/configuration:** Args `<verb> <device_ip> [device_password]`; exports `SESSION_VERB`; syncs repo then remote-executes local sessionctl script.
- **Dependencies:** `ssh`, `rsync`, remote script availability, password helper.
- **Integration role:** Remote control surface for session management; consistent with other remote workflows.
- **Risks:** Password passed as CLI arg to remote command; hardcoded remote path; extra sync step increases latency for simple session commands.
- **Study notes:** Keeps remote and local control logic unified by delegating to local script on target.

