# Research: sources/base-system/bluez/HACKING

## Purpose
Contributor workflow guide for building, testing, running, and submitting BlueZ patches.

## Important symbols/config
- Recommends `./bootstrap-configure` for repo builds.
- Explains maintainer mode behavior and local daemon execution (`bluetoothd -n -d`).
- Includes valgrind run recipe and patch submission etiquette.
- Explicit policy: no `Signed-off-by` lines for BlueZ patches.

## Dependencies
- Autotools toolchain, git email workflow, D-Bus policy setup for runtime testing.

## Integration role
Operational handbook aligning development workflow with project infrastructure and review process.

## Risks
- Following maintainer-mode settings in production packaging is explicitly discouraged.
- Missing policy details (subject prefix, patch splitting) can delay review acceptance.

## Study notes
- Strongly coupled to `.checkpatch.conf`, `.gitlint`, and bootstrap scripts.
