# Research: sources/virtualization-containers/podman/cmd/podman-mac-helper/uninstall.go

Source group: `group-034560-855e511c776e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman-mac-helper/install.go`

- **Purpose:** Implements `install` subcommand for macOS helper setup: installs a root-owned helper binary under a restricted prefix, writes a per-user LaunchDaemon plist, and loads it via `launchctl`.
- **Important symbols/config:**
  - `launchConfig` template defines launchd service `com.github.containers.podman.helper-{{.User}}`, runs helper as `root`, and binds socket `/private/var/run/podman-helper-{{.User}}.socket`.
  - `install()` resolves user (`getUser`), skips if plist exists, installs executable (`installExecutable`), writes plist to `/Library/LaunchDaemons/*.plist`, then `launchctl load`.
  - `installPrefix` (flag from `main.go`) controls destination root; default `/usr/local`.
  - `verifyRootDeep()` enforces root ownership along full path traversal and resolves symlinks with recursion-depth guard.
  - `restrictRecursive()` enforces no symlinks and sets `root:root` + `sticky|0755` from target dir up to prefix.
  - `copyFile()` copies current executable (`os.Executable`) to install target with `0755`.
- **Dependencies:**
  - Internal helpers: `getUser`, `runDetectErr`, `addPrefixFlag`.
  - External: `cobra`, `go.podman.io/storage/pkg/fileutils`, stdlib `template`, `syscall`, filesystem APIs.
- **Integration role:** Primary provisioning path for the helper service; bridges CLI invocation and launchd registration.
- **Risks/observations:**
  - `template.Must(...)` in runtime path can panic on template parse failure (unlikely but abrupt).
  - `copyFile` truncates existing destination and does not `fsync`; partial-write risk on abrupt failure.
  - Security hardening is strong but path/prefix correctness is critical; misconfigured `--prefix` may fail ownership checks.
- **Study notes:** Core security logic lives here (`verifyRootDeep`, `restrictRecursive`); this file is the best entry point for privilege-boundary analysis.

---

### `sources/virtualization-containers/podman/cmd/podman-mac-helper/main.go`

- **Purpose:** Defines root command, shared constants/utilities, root-only execution gate, user resolution, and subprocess error handling.
- **Important symbols/config:**
  - `defaultPrefix="/usr/local"`, `dockerSock="/var/run/docker.sock"`.
  - `main()` requires `euid==0`; exits otherwise.
  - `getUser()` derives effective non-root user from `SUDO_USER` then `USER`; rejects UID `0`.
  - `getUserInfo()` shells out to `/usr/bin/id -P` (CGO-independent) and parses colon-separated fields for username/uid/home.
  - `runDetectErr()` treats non-empty stderr as error for commands that may not signal failure reliably.
  - `readCapped()` caps read to 2048 bytes, then drains remainder.
  - `addPrefixFlag()` injects `--prefix` into install/uninstall commands.
- **Dependencies:** `cobra`, stdlib `os/exec`, `regexp`, parsing and IO packages.
- **Integration role:** Shared infrastructure used by install/uninstall/service command files; centralizes user identity and command execution policy.
- **Risks/observations:**
  - `readCapped()` uses `io.ReadFull`; short stderr/stdout may yield `n==0` with non-nil error, potentially discarding partial outputs in edge cases.
  - `runDetectErr()` may classify warnings on stderr as hard failures.
  - Environment-variable-based user selection can be brittle in unusual sudo contexts.
- **Study notes:** Understand `getUser` + `id -P` contract first; many paths depend on correct user/home derivation.

---

### `sources/virtualization-containers/podman/cmd/podman-mac-helper/service.go`

- **Purpose:** Hidden `service` subcommand executed by launchd socket activation; performs guarded update of `/var/run/docker.sock` symlink to user podman socket.
- **Important symbols/config:**
  - Protocol constants: `trigger="GO\n"`, `fail="NO"`, `success="OK"`.
  - `serviceRun()` ensures stdin is a socket (`fs.ModeSocket`) and rejects normal terminal execution.
  - `service()` requires target path in `os.Args[2]`, waits up to 5s for exact 3-byte trigger from stdin, then replaces `dockerSock` with symlink to target.
- **Dependencies:** stdlib only + `cobra`; relies on `dockerSock` from `main.go`.
- **Integration role:** Runtime action endpoint for launchd-managed helper socket; this is the operational behavior installed by `install.go`.
- **Risks/observations:**
  - Minimal handshake (`GO\n`) is simple and intentionally narrow, but not cryptographic auth.
  - TOCTOU/window around remove-and-symlink on shared path.
  - Uses `os.Args[2]` without further path validation in this file; safety depends on trusted launchd config generation.
- **Study notes:** This file defines the effective control protocol and failure codes; useful for client compatibility and threat modeling.

---

### `sources/virtualization-containers/podman/cmd/podman-mac-helper/uninstall.go`

- **Purpose:** Implements `uninstall` subcommand: unload/remove launchd service, delete plist and helper binary tree, and conditionally clean `/var/run/docker.sock`.
- **Important symbols/config:**
  - Service label: `com.github.containers.podman.helper-<user>`.
  - Attempts `launchctl unload <plist>`; fallback `launchctl remove <label>` and tolerates exit code `3` (service missing).
  - Removes plist in `/Library/LaunchDaemons`.
  - Removes helper dir: `<installPrefix>/podman/helper/<user>`.
  - For `dockerSock`, only deletes if symlink target matches expected user podman socket (`$HOME/.local/share/containers/podman/machine/podman.sock`).
- **Dependencies:** Internal `getUser`, `runDetectErr`, constants; external `fileutils.Lexists`; stdlib `os/exec`.
- **Integration role:** Cleanup/reversal counterpart to installation path, with conservative symlink deletion policy.
- **Risks/observations:**
  - On unload failures, warnings are printed but uninstall continues; may leave partially registered launchd state.
  - `os.RemoveAll(helperPath)` is broad by design; correctness depends on safe `installPrefix` and `userName`.
  - Symlink target comparison is strict string equality; equivalent-but-different path forms are not normalized.
- **Study notes:** The docker.sock cleanup guard is the key safety decision here: it avoids deleting sockets not owned by this helper’s expected configuration.

