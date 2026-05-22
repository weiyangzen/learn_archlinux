# Research: sources/base-system/bash/tests/misc/sigint-4.sh

## Purpose
Extends background-wait SIGINT scenario by adding an explicit interrupt trap.

## Important symbols and config
- `trap 'echo sigint' 2` sets SIGINT handler.
- Starts three background `sleep 5` jobs.
- Performs `wait`, prints markers, performs second `wait`, exits.

## Dependencies
- Bash trap + wait behavior for background jobs.
- Signal source to exercise trap path.

## Integration role
Used with `sigint-3.sh` to compare how SIGINT handling interacts with `wait` and job completion.

## Risks
- Signal timing races can yield different visible traces.
- No assert framework in-file; requires harness or manual interpretation.

## Study notes
Identical structure to `sigint-3.sh` except trap line, making A/B behavior comparison straightforward.
