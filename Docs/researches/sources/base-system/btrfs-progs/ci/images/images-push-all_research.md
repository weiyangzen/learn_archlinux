# Research: sources/base-system/btrfs-progs/ci/images/images-push-all

## Purpose
Pushes all `ci-*` images to Docker Hub with `latest` tag under the `kdave` namespace.

## Important symbols/config
- Safety notice: `echo "WARNING: You are not supposed to run this"`.
- `hubname=kdave`, `tag=latest` define push destination.
- Iterates `ci-*`, lowercases folder name via Bash-style expansion: `dir="${dir,,}"`.
- Push command: `docker push "$hubname/$dir:$tag"`.

## Dependencies
- Declared shell: `/bin/sh`, but implementation uses `${var,,}` (Bash-specific lowercase expansion).
- Tools: Docker CLI.
- Registry auth must already be configured (`docker login`).

## Integration role
Final publication step after local base refresh and rebuild (`images-base-update` -> `images-build-all` -> `images-push-all`).

## Risks
- Portability bug: `${dir,,}` is not POSIX; may fail under shells like `dash` despite `#!/bin/sh`.
- High-impact operation (publishing tags) with only a warning prompt, no confirmation gate.
- Uses mutable `latest` tag, which can reduce reproducibility.

## Study notes
This script mixes release automation intent with a cautionary manual warning, indicating maintainers treat image pushing as controlled/rare.
