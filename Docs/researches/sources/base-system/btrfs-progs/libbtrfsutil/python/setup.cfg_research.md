# Research: sources/base-system/btrfs-progs/libbtrfsutil/python/setup.cfg

## Purpose
Holds lightweight tooling configuration for Python style checks.

## Important Symbols / Config
- `[pycodestyle]`
- `max-line-length = 120`

## Dependencies
- Relevant to local lint tooling/tests that invoke `pycodestyle`.

## Integration Role
Defines formatting expectations for Python sources/tests in this subtree.

## Risks
- If CI tooling uses a different line-length policy, style drift/noise can appear.

## Study Notes
- No packaging/build metadata here; all build logic is in `setup.py`.
