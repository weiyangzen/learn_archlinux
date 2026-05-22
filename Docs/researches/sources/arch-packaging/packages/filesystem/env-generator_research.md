# Research: sources/arch-packaging/packages/filesystem/env-generator

## Purpose
Systemd environment generator that defines baseline system `PATH`.

## Important symbols/config
- POSIX shell script emits one line:
- `PATH=/usr/local/sbin:/usr/local/bin:/usr/bin`

## Dependencies
- Installed to `/usr/lib/systemd/system-environment-generators/10-arch` and run by systemd manager startup.

## Integration role
Ensures predictable minimal path ordering for services/system environment.

## Risks
- Omitting paths can break service command resolution; adding unsafe paths can alter execution trust model.

## Study notes
- Complements `/etc/profile` PATH setup for interactive shells.
