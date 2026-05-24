# Research: sources/virtualization-containers/distrobox/extras/distrobox-example-manifest.ini

Source group: `group-029508-2fcf6c4e8092`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/distrobox/extras/distrobox-example-manifest.ini`

- **Purpose**: Example `assemble` manifest showing container section structure and supported keys for Distrobox container definitions.
- **Important symbols/configuration**:
  - Section-per-container: `[generic1]`, `[arch]`, `[tumbleweed_distrobox]`.
  - Runtime/isolation flags: `unshare_netns`, `unshare_ipc`, `root`, `nvidia`, `init`, `pull`, `start_now`.
  - Image/runtime setup: `image`, `home`, `volume`, `additional_flags`.
  - Lifecycle hooks: `pre_init_hooks`, `init_hooks`.
  - Export surface: `exported_apps`, `exported_bins`, `exported_bins_path`.
- **Dependencies**:
  - OCI image sources (`archlinux:latest`, `registry.opensuse.org/...`).
  - Package managers inside target distros (`additional_packages` values imply distro-specific repos).
  - Host/container bridge helpers (e.g., `distrobox-host-exec` symlink usage in hooks).
- **Integration role**: Serves as documentation-by-example for provisioning reproducible Distrobox environments, including dev tooling bootstrap and host-command passthrough.
- **Risks**:
  - Repeated `additional_packages` and `init_hooks` keys depend on parser semantics (append vs override); behavior must match assemble parser.
  - Unquoted values with spaces can break parsing (file itself warns about quoting).
  - Hooks execute arbitrary commands, creating supply-chain and privilege risk if untrusted.
  - `start_now=true` and `pull=true` add side effects at assembly time.
- **Study notes**:
  - Compare this file against actual parser implementation to confirm multi-key merge behavior.
  - Map each key to CLI equivalents in `distrobox assemble/create` docs for exact precedence rules.

## `sources/virtualization-containers/distrobox/extras/docker-host`

- **Purpose**: Wrapper around `docker` that special-cases `distrobox`-managed containers during `exec`.
- **Important symbols/configuration**:
  - `id` extraction via regex for 64-char container IDs.
  - `DOCKER_COMMAND` and `ENV_COMMAND` switch to `flatpak-spawn --host ...` when `FLATPAK_ID` is set.
  - Label gate: `docker inspect ... Labels["manager"] == "distrobox"`.
  - VS Code server workaround: ensures `$HOME/.vscode-server` links to `/var/tmp/.vscode-server`.
  - Argument rewrite:
    - Replace `root:root` with `${USER}:${USER}`.
    - On `exec`, inject host env vars as repeated `--env KEY=VAL`, filtered by deny regex.
- **Dependencies**:
  - `docker`, `printenv`, `grep`, `tr`, POSIX shell tools.
  - Flatpak host access for sandboxed execution.
- **Integration role**: Preserves host-like user/env behavior when entering Distrobox containers via Docker, improving dev UX (especially VS Code remote and env propagation).
- **Risks**:
  - `$@` parsing through `echo` is fragile for unusual whitespace/quoting.
  - Env injection denylist may miss sensitive vars or over-filter needed vars.
  - Assumes 64-char ID is present in args; named-container usage may skip logic.
  - Rewriting arguments with `set --` is sensitive to ordering/edge cases.
- **Study notes**:
  - Cross-check with referenced `distrobox-enter` env filter logic for parity.
  - Test with commands using container names, not IDs, and with complex `docker exec` arg layouts.

## `sources/virtualization-containers/distrobox/extras/install-podman`

- **Purpose**: Deprecated stub script that only redirects users to updated installation docs.
- **Important symbols/configuration**:
  - Prints deprecation notice plus two GitHub doc URLs.
  - Hard exits with `exit 1`.
  - Includes GPL-3.0-only header and project provenance.
- **Dependencies**: Only `/bin/sh` and `echo`.
- **Integration role**: Prevents use of outdated install flow and funnels users to maintained static `podman-launcher` guidance.
- **Risks**:
  - Any automation still calling this script will fail by design.
  - If linked docs move, script becomes a dead-end.
- **Study notes**:
  - Locate call sites in repo/docs to ensure deprecation is clearly surfaced and non-breaking for installers.

## `sources/virtualization-containers/distrobox/extras/podman-host`

- **Purpose**: Podman equivalent of `docker-host`; wrapper adjusts `podman exec` behavior for Distrobox containers.
- **Important symbols/configuration**:
  - Same core structure as `docker-host` with `PODMAN_COMMAND`.
  - Flatpak fallback: `flatpak-spawn --host podman`.
  - Distrobox detection via container label `manager=distrobox`.
  - VS Code server symlink workaround under container user context.
  - Argument rewrites: `root:root -> ${USER}:${USER}`, inject filtered host env vars after `exec`.
- **Dependencies**:
  - `podman`, `printenv`, standard shell utilities.
  - Flatpak host escape path when sandboxed.
- **Integration role**: Makes Podman-backed Distrobox sessions behave consistently with host user/env expectations and editor tooling.
- **Risks**:
  - Same parsing and env-filtering fragility as Docker script.
  - Divergence risk if Docker and Podman wrappers are edited separately.
- **Study notes**:
  - Treat `docker-host`/`podman-host` as paired logic; consider shared helper to reduce drift.
  - Validate behavior under rootless Podman and different `podman exec` argument patterns.

## `sources/virtualization-containers/distrobox/extras/vscode-distrobox`

- **Purpose**: Opens a path inside a named Distrobox container in VS Code Remote Containers URI format.
- **Important symbols/configuration**:
  - Encodes container name as hex JSON fragment:
    - `{"containerName":"<name>"}` -> `od -t x1` -> compact hex string.
  - VS Code command resolution:
    - Prefer native `code`.
    - Fallback to Flatpak app `com.visualstudio.code`.
    - Exit `127` if unavailable.
  - Launch URI: `vscode-remote://attached-container+<hex>/<realpath arg2>`.
- **Dependencies**:
  - `code` CLI or Flatpak VS Code.
  - `od`, `tr`, `realpath`, `flatpak` (for fallback path).
- **Integration role**: Convenience bridge from Distrobox context to VS Code attached-container workflow.
- **Risks**:
  - Assumes URI encoding format expected by VS Code remains stable.
  - Requires valid `realpath` target; non-existent path may fail.
  - `flatpak list | grep` detection can be slower/brittle vs direct command probing.
- **Study notes**:
  - Verify compatibility against current VS Code Remote extension URI handling.
  - Test with container names containing special characters and with relative paths.

