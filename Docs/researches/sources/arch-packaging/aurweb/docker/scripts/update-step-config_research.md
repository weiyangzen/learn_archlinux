# Research: `sources/arch-packaging/aurweb/docker/scripts/update-step-config`

## Purpose
Mutates a step-ca JSON config file to ensure certificate authority claim policy includes a max TLS certificate duration of one year (`8800h`).

## Important symbols and config
- Python constants:
  - `CA_CONFIG = sys.argv[1]`
- JSON load/update pattern:
  - Ensures `data["authority"]` and nested `["claims"]` objects exist.
  - Sets `data["authority"]["claims"] = {"maxTLSCertDuration": "8800h"}`.
- Writes JSON back in-place with `json.dump(data, f)`.

## Dependencies
- Python runtime and stdlib modules: `json`, `sys`.
- Caller must provide valid path argument and writable config file.
- Input config must be parseable JSON.

## Integration role
- Configuration preprocessing helper for local CA stack launched by `run-ca.sh`.
- Encodes deterministic CA claim policy likely needed for development TLS behavior and certificate lifecycle.

## Risks
- Overwrites entire `claims` object, potentially deleting other pre-existing claim settings.
- No argument count or exception handling; bad input path/JSON causes hard failure.
- Output formatting is compact and non-preserving (key order/indent may change), affecting diffs/readability.

## Study notes
- Script is intentionally narrow; if broader claim merging is needed, this is the first place to harden.
