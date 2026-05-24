# Research: sources/multimedia/alsa-ucm-conf/ucm/README.md

Source group: `group-022916-5e67c5e1ea7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm/README.md`

### Purpose
- Documents that this `ucm/` directory contains **legacy ALSA UCM v1 syntax** configuration files.
- Establishes project direction: **new configurations must be added under `ucm2/`**, not here.

### Important symbols / configuration
- Key terms explicitly present:
- `Use Case Configuration files v1 syntax`
- `ucm` (legacy tree)
- `ucm2` (current target tree for new config work)

### Dependencies
- No code-level dependencies in this file.
- Implicit domain dependency: ALSA UCM configuration ecosystem and its v1 vs v2 layout conventions.

### Integration role
- Acts as a policy/guardrail note for contributors navigating the repo.
- Prevents accidental extension of deprecated config structure by redirecting authoring to `ucm2`.

### Risks
- If ignored, contributors may add new configs to `ucm/`, creating maintenance split across legacy and current formats.
- Brief wording may be missed in automation or bulk edits unless checks enforce path policy.

### Study notes
- Treat `ucm/` as historical/reference content unless migration/compatibility work explicitly requires it.
- For active research or edits, prioritize tracing equivalent files and conventions in the `ucm2` tree.

