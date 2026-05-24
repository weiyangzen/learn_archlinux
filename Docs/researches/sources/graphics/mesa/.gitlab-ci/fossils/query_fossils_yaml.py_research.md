# Research: sources/graphics/mesa/.gitlab-ci/fossils/query_fossils_yaml.py

Source group: `group-020563-dac4ef86a50b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/.gitlab-ci/fossils/fossils.sh`

**Purpose**
- CI helper that pulls “fossil” artifacts (via Git LFS) from a fossils database repo and replays them with `fossilize-replay`.
- Uses a YAML config as control plane for DB repo/commit and fossil paths.

**Important symbols / configuration**
- `FOSSILS_SCRIPT_DIR`: location of helper scripts (used to call Python YAML query tool).
- `FOSSILS_YAML`: absolute path to YAML input (`$1`).
- `FOSSILS_RESULTS`: output directory (`$2`), used for replay log output.
- `clone_fossils_db(repo, commit)`: clones `fossils-db` and resets to commit/ref (`commit` or `origin/commit` fallback).
- `query_fossils_yaml(...)`: wrapper around `query_fossils_yaml.py`.
- `create_clean_git` / `restore_clean_git`: snapshots/restores `.git` into `.clean_git` to limit object growth during repeated git/LFS operations.
- `fetch_fossil(path)`: runs `git lfs pull -I <path>` (comma transformed to `?`) and verifies file existence.

**Dependencies**
- Runtime tools: `bash`, `git`, `git-lfs`, `python3`, `fossilize-replay`, `grep`, `readlink`, `cp`, `rm`.
- Local dependency: `query_fossils_yaml.py`.
- External data/config: fossils YAML schema (`fossils-db.repo`, `fossils-db.commit`, `fossils[*].path`).

**Integration role**
- Sits in Mesa CI fossils pipeline; orchestrates fetching and replaying trace inputs to detect crashes/hangs.
- Produces replay diagnostics at `$FOSSILS_RESULTS/fossil_replay.txt`.

**Risks / sharp edges**
- `exit $ret` at end: `ret` is local to `fetch_fossil`; outside function it may be unset/empty, leading to ambiguous final status.
- `fossilize-replay` redirection is unusual (`1>&2 2> file`): stderr goes to file, stdout to original stderr; intent may be surprising.
- Unquoted `rm $fossil` and loop via command substitution can break with whitespace/glob chars in paths.
- Assumes YAML keys exist; missing keys lead to Python exceptions and script failure.
- Repeated full `.git` copy/restore can be expensive on large repos despite space-saving intent.

**Study notes**
- Verify expected YAML schema from calling CI job definitions.
- Check whether final exit code bug is known/fixed elsewhere.
- Confirm whether comma-to-`?` mapping in LFS include pattern is required for specific fossil naming conventions.

---

### FILE: `sources/graphics/mesa/.gitlab-ci/fossils/query_fossils_yaml.py`

**Purpose**
- Small CLI utility to extract specific fields from fossils YAML for shell consumption.

**Important symbols / configuration**
- Subcommands:
  - `fossils_db_repo` → prints `y['fossils-db']['repo']`
  - `fossils_db_commit` → prints `y['fossils-db']['commit']`
  - `fossils` → prints newline-separated `path` values from `y['fossils']`
- `--file` is required and points to the YAML source.
- Uses `yaml.safe_load`.

**Dependencies**
- Python 3 standard library: `argparse`.
- Third-party: `PyYAML` (`import yaml`).

**Integration role**
- Called by `fossils.sh` to avoid ad-hoc YAML parsing in shell.
- Serves as the single schema reader for repo/commit/fossils path extraction.

**Risks / sharp edges**
- No schema validation or defensive checks; missing keys/types will raise exceptions.
- `args.func(args)` assumes a subcommand is always provided; otherwise `AttributeError`.
- Emits raw values only (no error codes/messages tailored for shell scripts).

**Study notes**
- Candidate hardening: default subcommand handling, explicit key checks, and stable non-zero exit codes with readable stderr.
- If YAML evolves, this script is the narrow compatibility point to update.

