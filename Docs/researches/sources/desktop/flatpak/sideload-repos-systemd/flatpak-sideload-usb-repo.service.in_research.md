# Research: sources/desktop/flatpak/sideload-repos-systemd/flatpak-sideload-usb-repo.service.in

Source group: `group-009710-18a8cb0bc7a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/sideload-repos-systemd/flatpak-create-sideload-symlinks.sh`

- **Purpose**
  - User-session helper script (invoked by systemd unit) that maintains symlinks in `/run/flatpak/sideload-repos/` pointing to currently mounted media directories, so Flatpak can discover sideload repos on removable drives.

- **Important symbols / behavior**
  - `media_dir=${1:?...}`: requires media root path argument.
  - `shopt -s nullglob`: avoids literal glob strings when no matches exist.
  - First loop over `"$media_dir"/*`:
    - skips non-directories.
    - creates stable link name: `unique_name=automount$(systemd-escape "$f")`.
    - avoids overwrite if link already exists.
    - creates symlink into `/run/flatpak/sideload-repos/`.
  - Second loop over `/run/flatpak/sideload-repos/automount*`:
    - checks owner via `stat -c '%u'`.
    - only touches entries owned by current user (`$UID`).
    - removes broken symlinks.

- **Dependencies**
  - Runtime tools: `systemd-escape`, `stat`, `ln`, `rm`, POSIX/Bash shell features.
  - Directory contract: `/run/flatpak/sideload-repos` must already exist (created elsewhere via tmpfiles).

- **Integration role**
  - Core reconciliation logic for the `.service` unit; maps media mountpoints into Flatpak’s sideload discovery directory whenever path events occur.

- **Risks / edge cases**
  - Assumes user-owned links for cleanup; stale links with different ownership are skipped.
  - Symlink creation is best-effort; transient mount/unmount races can leave temporary inconsistencies.
  - No explicit repo-content validation by design (intentional to support immediate post-copy testing).

- **Study notes**
  - Key design choice: link all mount directories, not only verified Flatpak repos.
  - `systemd-escape` naming prevents path collision/invalid filename issues.


## FILE: `sources/desktop/flatpak/sideload-repos-systemd/flatpak-sideload-usb-repo.path.in`

- **Purpose**
  - Template for a user-level systemd `.path` unit that triggers updates when per-user media mount directory changes.

- **Important symbols / configuration**
  - `PathChanged=@media_dir@/%u`: watches user-specific mount root (placeholders substituted at build/install time).
  - `WantedBy=default.target`: starts with user session default target when enabled.

- **Dependencies**
  - systemd user instance.
  - Build-time substitution values (`@media_dir@`).
  - Operational dependency on `/run/flatpak/sideload-repos` existence (documented in comments).

- **Integration role**
  - Event source that activates the corresponding oneshot service to refresh sideload symlinks on insert/remove and session start workflows.

- **Risks / edge cases**
  - Effectiveness depends on mount layout matching `@media_dir@/%u`.
  - If media changes do not emit expected path events, updates may lag until next trigger.

- **Study notes**
  - This unit contains no execution logic itself; it is a trigger layer in the pipeline.


## FILE: `sources/desktop/flatpak/sideload-repos-systemd/flatpak-sideload-usb-repo.service.in`

- **Purpose**
  - Template for user-level oneshot service that runs the symlink maintenance script.

- **Important symbols / configuration**
  - `Type=oneshot`: run-to-completion task, no long-lived daemon.
  - `ExecStart=@libexecdir@/flatpak-create-sideload-symlinks.sh @media_dir@/%u`: passes user media dir as argument.
  - `WantedBy=default.target`: can be enabled in user session.

- **Dependencies**
  - Built/installed helper script in `@libexecdir@`.
  - Correct placeholder substitution for `@media_dir@` and `@libexecdir@`.
  - Typically paired with `.path` unit trigger.

- **Integration role**
  - Execution layer that performs actual filesystem reconciliation when activated by path events or manual start.

- **Risks / edge cases**
  - If script path/arguments are misconfigured at build time, service silently fails at runtime unless logs are inspected.
  - Oneshot execution timing could race with rapid mount churn.

- **Study notes**
  - Keep in mind this is user-instance scope, not system-instance scope.


## FILE: `sources/desktop/flatpak/sideload-repos-systemd/meson.build`

- **Purpose**
  - Build/install wiring for sideload-repos systemd integration artifacts.

- **Important symbols / configuration**
  - `install_data('flatpak-create-sideload-symlinks.sh', install_dir: libexecdir, install_mode: rwxr-xr-x)`.
  - `configure_file(...service.in -> service, configuration: service_conf_data, install_dir: systemduserunitdir)`.
  - `configure_file(...path.in -> path, configuration: service_conf_data, install_dir: systemduserunitdir)`.
  - `install_data('tmpfiles.d/flatpak-sideload-repos.conf', install_dir: tmpfilesdir)`.

- **Dependencies**
  - Meson options: `libexecdir`, `systemduserunitdir`, `tmpfilesdir`.
  - `service_conf_data` object must define substitution tokens used in `.in` files.

- **Integration role**
  - Connects script, unit templates, and tmpfiles config into final installation layout so runtime pieces can work together.

- **Risks / edge cases**
  - Missing/incorrect Meson options or `service_conf_data` keys break generated unit correctness.
  - Incorrect install dirs can make units undiscoverable by systemd user manager.

- **Study notes**
  - This file is the deployment contract: runtime behavior depends on these path substitutions and install locations being coherent.

