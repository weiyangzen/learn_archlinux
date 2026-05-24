# Research: sources/gaming/gamescope/.vscode/launch.json

Source group: `group-017856-b6cfc0a7f44f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/.vscode/launch.json`

- **Purpose**
  - Defines a VS Code debug profile to **attach GDB remotely** to a running `gamescope` process on a SteamOS device.

- **Important symbols / configuration**
  - `inputs.device_ip`: gets target host via `shellCommand.execute` + prompt.
  - `inputs.gamescope_pid`: resolves PID using `ssh steamos@${input:device_ip} 'pidof gamescope'`.
  - `inputs.device_password`: masked prompt used by `sshpass`.
  - `configurations[0]` (`Attach to Gamescope (Remote)`):
    - `type: cppdbg`, `request: attach`, `MIMode: gdb`.
    - `program`: remote binary path `/home/steamos/gamescope_local/build.local/src/gamescope`.
    - `processId`: from dynamic PID input.
    - `pipeTransport`: wraps GDB over SSH via `sshpass`.
    - `sourceFileMap`: maps remote source root to local `${workspaceFolder}`.
    - `setupCommands`: pretty-printing + Intel disassembly flavor.

- **Dependencies**
  - VS Code C/C++ debugger (`cppdbg`), shell-command input provider (`shellCommand.execute` extension), `gdb`, `ssh`, `sshpass`, remote user `steamos`, and running `gamescope`.

- **Integration role**
  - Complements deploy/session scripts by enabling **post-deploy live attach debugging** against a SteamOS target with source mapping back to local checkout.

- **Risks**
  - Password passed to `sshpass` (credential exposure risk in process/context).
  - Assumes fixed remote paths and username; breaks if layout differs.
  - `pidof gamescope` may return multiple PIDs or empty result.
  - Uses nonstandard command-input mechanism; depends on extension availability.
  - Trailing commas imply JSONC-style tolerance; strict JSON tooling may fail.

- **Study notes**
  - Verify expected remote tree and build output path before relying on attach.
  - Confirm multi-process behavior of `gamescope` on target and PID selection strategy.
  - Consider key-based SSH + agent for safer auth flow.

---

## `sources/gaming/gamescope/.vscode/tasks.json`

- **Purpose**
  - Provides VS Code task runners for **build/install**, **session control**, and **reset-to-system** workflows on SteamOS devices (local and remote variants).

- **Important symbols / configuration**
  - `inputs.device_ip`, `inputs.device_password`: runtime prompts for target/auth.
  - Build tasks:
    - `Build + Install ... (local)`: `tools/build_and_install_on_steamos_device_local.sh`.
    - `Build + Install ... (remote)`: `tools/build_and_install_on_steamos_device_remote.sh`.
    - Both use `$gcc` problem matcher with file location rooted at `${workspaceFolder}/src/`.
  - Session tasks:
    - `steamos_sessionctl_local.sh` / `steamos_sessionctl_remote.sh` with `start|stop|restart`.
  - Reset tasks:
    - `reset_to_system_gamescope_local.sh` / `_remote.sh`.
  - All tasks use dedicated terminal panel and are marked build-group default.

- **Dependencies**
  - Existence/executability of scripts under `./tools/`.
  - Shell environment with SSH/access assumptions embedded in those scripts.
  - VS Code task runner + GCC-style output formatting for matcher usefulness.

- **Integration role**
  - Acts as the **developer operations entrypoint** in editor: deploy updated Gamescope, restart SteamOS session to pick changes up, and rollback to system version.

- **Risks**
  - Password passed as CLI arg to scripts (visible in process args/history depending environment).
  - Multiple tasks marked `isDefault: true` in same group may cause ambiguous default build behavior.
  - Heavy reliance on script internals not validated here.
  - Same JSONC/strict-JSON portability concern due to trailing commas.

- **Study notes**
  - Inspect each `tools/*.sh` for auth handling, restart semantics, and failure modes.
  - Validate whether “local” vs “remote” implies different transport/build location assumptions.
  - If reliability issues appear, start with problem matcher path assumptions and script exit codes.

