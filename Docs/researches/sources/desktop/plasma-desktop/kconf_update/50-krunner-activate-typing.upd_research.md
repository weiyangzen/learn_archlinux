# Research: sources/desktop/plasma-desktop/kconf_update/50-krunner-activate-typing.upd

Source group: `group-011930-2209d1cea479`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kconf_update/50-krunner-activate-typing.sh`

**Purpose**
- Migration script for KDE `kconf_update` to normalize KRunner “activate when typing on desktop” behavior.
- It only acts when user config already contains `ActivateWhenTypingOnDesktop`; it does not create new keys.

**Important symbols / configuration**
- `CONFIG_FILE`: resolved from `$HOME/.config/krunnerrc` first, then `${XDG_CONFIG_HOME}/krunnerrc`.
- `ActivateWhenTypingOnDesktop`: key searched and removed from `krunnerrc` (migrates to default behavior).
- `OLDVAL`: parsed previous value of `ActivateWhenTypingOnDesktop`.
- Conditional follow-up for `OLDVAL=false`: tries to set `useTypeAhead=true` in plasma applet config files.
- `SEARCH_DIR="${XDG_CONFIG_HOME:-$HOME/.config}"`: fallback root for `find` when standard applet file paths are absent.
- Backup behavior: `cp -a <file> <file>.bak` before edits (best-effort).

**Dependencies**
- Shell + common Unix tools: `grep`, `awk`, `cp`, `sed`, `find`.
- Relies on writable user config files in XDG/home config paths.

**Integration role**
- Executed by KDE’s `kconf_update` framework during config migration.
- Bridges old explicit per-user disablement to newer default-driven behavior by removing stale key and, in one case, updating matching plasmoid option.

**Risks / edge cases**
- Shebang is `sh`, but script uses Bash-specific features (`arrays`, process substitution `< <(...)`), so strict `/bin/sh` implementations may fail.
- Comment says “only flips false->true”, but actual logic deletes `ActivateWhenTypingOnDesktop` regardless of value when key exists.
- Broad `sed` replacement for `useTypeAhead` updates all matching lines in file; no section-scoping to specific containment/plugin context.
- Duplicate candidate paths possible when `$HOME/.config == $XDG_CONFIG_HOME`; harmless but redundant work.
- Backup failures are ignored (`|| true`), so recovery is best-effort only.

**Study notes**
- Compare intended migration semantics against implementation (delete vs flip) to confirm design intent.
- Verify runtime shell for `kconf_update` script execution in Plasma packaging; portability depends on whether `sh` is Bash-compatible.
- Check if `useTypeAhead` should be scoped to specific applet sections to avoid unintended config changes.

---

### `sources/desktop/plasma-desktop/kconf_update/50-krunner-activate-typing.upd`

**Purpose**
- Registers the migration with KDE `kconf_update`.

**Important symbols / configuration**
- `Version=6`: update metadata version marker used by `kconf_update`.
- `Id=50-krunner-activate-typing`: unique migration identifier.
- `Script=50-krunner-activate-typing.sh,sh`: script entry and declared interpreter token.

**Dependencies**
- KDE `kconf_update` engine that parses `.upd` files and runs referenced scripts.
- Co-location/availability of `50-krunner-activate-typing.sh`.

**Integration role**
- Discovery/dispatch manifest tying this migration into Plasma Desktop upgrade flow.

**Risks / edge cases**
- Interpreter token `sh` in `.upd` combined with Bash-only constructs in script can cause execution incompatibility on systems where `sh` is not Bash.
- If `Id` handling depends on uniqueness across all updates, naming collisions could suppress or confuse execution (no evidence here, just standard `.upd` concern).

**Study notes**
- Confirm exact `kconf_update` `.upd` semantics for `Version` and `Script` interpreter mapping in current Plasma branch.
- Validate migration is idempotent in repeated runs (script appears mostly idempotent except repeated `.bak` overwrites).

