# Research: sources/input/xkeyboard-config/scripts/extract-group-names-from-symbols.sh

Source group: `group-022852-a5af7c7702cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/scripts/extract-group-names-from-symbols.sh`
- **Purpose:** Extracts `name[Group1]` entries from all files in a symbols directory, normalizes each line, and sorts output.
- **Important symbols/config:**
  - Positional arg `$1`: target directory.
  - Pipeline: `grep 'name\[Group1\]' * | sed ... | sort`.
  - `sed` strips prefix up to `=` and trailing `;`.
- **Dependencies:** POSIX shell, `pushd/popd` support, `grep`, `sed`, `sort`.
- **Integration role:** Lightweight reporting helper for layout/group naming inventory from symbols sources.
- **Risks:**
  - Uses unquoted `pushd $1`; paths with spaces break.
  - `grep ... *` only scans files in current level (no recursion).
  - Assumes formatting compatible with the `sed` expression.
  - `pushd/popd` are not guaranteed in strict `/bin/sh` on all systems.
- **Study notes:** Run as `./extract-group-names-from-symbols.sh ../symbols`; output format is `<file>:<group-name>`.

### `sources/input/xkeyboard-config/scripts/publish.sh`
- **Purpose:** Uploads a file to an X.Org user web directory via `scp`.
- **Important symbols/config:**
  - Usage: `publish.sh filename (acc)`.
  - `acc` defaults to `svu`.
  - Destination: `${acc}@www.x.org:/home/svu/public_html`.
- **Dependencies:** POSIX shell, SSH/SCP access, valid remote account/key setup.
- **Integration role:** Maintainer convenience script for publishing artifacts.
- **Risks:**
  - Destination path is hardcoded to `/home/svu/public_html` even when `acc` changes.
  - No pre-check for file existence or transfer success beyond `scp` exit behavior.
  - Uses HTTP URL in output message.
- **Study notes:** Likely personal/maintainer utility rather than portable project automation.

### `sources/input/xkeyboard-config/scripts/pull_translations.sh`
- **Purpose:** Syncs latest translations from Translation Project into local `po/`.
- **Important symbols/config:**
  - Requires execution from repository top level (`po` directory check).
  - `project=xkeyboard-config`.
  - `rsync -Lrtvz translationproject.org::tp/latest/$project/ po`.
- **Dependencies:** POSIX shell, `rsync`, network access to Translation Project rsync module.
- **Integration role:** Localization update step for translation refresh workflows.
- **Risks:**
  - No retry/error handling or post-sync validation.
  - Pulls directly from remote “latest”; reproducibility depends on remote state.
- **Study notes:** Safe guardrail exists (`po` directory presence), but script is intentionally minimal.

### `sources/input/xkeyboard-config/scripts/registry.py`
- **Purpose:** Queries XKB registry via `xkbcli list`, parses YAML, filters layouts by Latin coverage, and exports results (CSV or debug print).
- **Important symbols/config:**
  - `Registry.load(...)` executes `xkbcli list --load-exotic` with optional `--skip-default-paths`, roots, and `--ruleset`.
  - `Layout` dataclass stores `layout`, `variant`, `description`, `extra`.
  - `filter_latin_layouts(...)` checks presence of `A-Z` and `a-z` keysyms via `xkbcommon.ForeignKeymap`.
  - CLI requires at least one `--xkb-root`; subcommand `layouts`; optional `--latin` / `--non-latin`; optional `--csv`.
- **Dependencies:** Python 3, `PyYAML`, external `xkbcli`, project `tests/xkbcommon` helper module.
- **Integration role:** Analysis/reporting utility for keyboard layout classification, likely used in maintenance or data export tasks.
- **Risks:**
  - No `subprocess` return-code check before YAML parse.
  - `Option`/`Model` handling is incomplete (`FIXME` placeholders).
  - Latin heuristic is strict and may misclassify layouts using dead keys/compose paths.
  - Imports `Sequence` twice (from `collections.abc` and `typing`), indicating minor type-hygiene issue.
- **Study notes:** Debug mode enriches outputs with missing characters; CSV dialect changes when debug is on.

### `sources/input/xkeyboard-config/scripts/symbols-tree.py`
- **Purpose:** Parses XKB symbols files and prints recursive include trees by section.
- **Important symbols/config:**
  - `XkbSymbols`: section model (`file`, `name`, `includes`).
  - `XkbLoader`: singleton cache for parsed files; parses sections/includes with `pyparsing`.
  - `print_section(...)`: recursively resolves includes, defaulting missing include variant to `"basic"`.
  - CLI accepts `--xkb-root`, `file-or-directory`, optional `section`.
- **Dependencies:** Python 3, `pyparsing`, filesystem traversal (`os.walk`).
- **Integration role:** Impact analysis tool to understand include chains when editing symbols sections.
- **Risks:**
  - Recursive include traversal has no explicit cycle detection; cyclic includes could recurse indefinitely.
  - Parser is intentionally partial; non-matching syntax may be skipped (exceptions swallowed per file).
  - Assumption that default section is `"basic"` may be wrong for some files.
  - Comment notes unresolved subdirectory edge case when no `--xkb-root`.
- **Study notes:** Best used with explicit `--xkb-root` to reduce path ambiguity; directory mode silently ignores parser failures per file.

