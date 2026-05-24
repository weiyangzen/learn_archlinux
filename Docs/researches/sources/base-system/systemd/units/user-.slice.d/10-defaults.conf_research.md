# Research: sources/base-system/systemd/units/user-.slice.d/10-defaults.conf

Source group: `group-009184-56d3d6d0c904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/units/user-.slice.d/10-defaults.conf`

### Purpose
Defines default behavior for per-UID user slices (`user-<uid>.slice`) via a drop-in config. It sets lifecycle and task-limit defaults for user-managed processes.

### Important symbols / configuration
- `[Unit]`
- `Description=User Slice of UID %j`
- `%j` is a systemd specifier (used here to render the UID-like suffix from the unit naming context).
- `Documentation=man:user@.service(5)` links this slice behavior to the per-user service model.
- `StopWhenUnneeded=yes` allows the slice to be stopped when nothing depends on it.
- `[Slice]`
- `TasksMax=33%` caps total tasks in this slice to one-third of the global task limit basis used by systemd.

### Dependencies
- systemd unit loading/override mechanism (`user-.slice.d` drop-in directory).
- Templated user services (`user@.service`) that run user managers and place processes in user slices.
- Kernel/system task accounting limits (used by `TasksMax` interpretation).

### Integration role
Acts as a default policy layer for all instantiated user slices, influencing process scalability and cleanup behavior across all logged-in or lingering users.

### Risks
- `TasksMax=33%` can be restrictive for process-heavy developer/CI/user workloads (fork-heavy shells, browsers, containers, language servers).
- `StopWhenUnneeded=yes` may surprise setups expecting persistent slice presence unless explicitly required by active units.

### Study notes
- Verify how this drop-in composes with distro/local overrides in `/etc/systemd/system/user-.slice.d/`.
- Check effective runtime values with `systemctl show user-<uid>.slice -p TasksMax -p StopWhenUnneeded`.
- Compare against upstream/system release defaults when diagnosing user-session process-limit issues.

