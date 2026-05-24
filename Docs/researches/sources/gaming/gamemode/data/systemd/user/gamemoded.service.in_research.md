# Research: sources/gaming/gamemode/data/systemd/user/gamemoded.service.in

Source group: `group-017847-e289dc4f0d96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamemode/data/systemd/user/gamemoded.service.in`

### Purpose
Systemd **user service template** for launching `gamemoded` in a per-user session. It defines how GameMode’s daemon is started and identified on D-Bus.

### Important symbols / configuration
- `Type=dbus`: Service readiness is tied to D-Bus name acquisition.
- `BusName=com.feralinteractive.GameMode`: Canonical D-Bus name clients use to discover and talk to GameMode.
- `NotifyAccess=main`: Main process can send readiness/status notifications.
- `ExecStart=@BINDIR@/gamemoded`: Build-time-substituted path to daemon binary (`@BINDIR@` is a template variable).
- `WantedBy=default.target`: Enables autostart in the user systemd default target when installed/enabled.

### Dependencies
- User-level `systemd` with D-Bus integration.
- A working user D-Bus session bus.
- Installed `gamemoded` binary at substituted bindir path.

### Integration role
This unit is the runtime bridge between packaging/build output and desktop/session startup behavior. It ensures the GameMode daemon is available via D-Bus for client tools/games.

### Risks / caveats
- If `@BINDIR@` substitution is wrong, service fails at startup.
- If D-Bus name cannot be acquired (already owned/misconfigured bus), service start fails.
- User-session scope means behavior depends on user login/session lifecycle.

### Study notes
- `.service.in` indicates it is not final; build tooling generates the concrete unit.
- `Type=dbus` + `BusName` is a strict contract: daemon must claim exactly this bus name for systemd to treat startup as successful.


