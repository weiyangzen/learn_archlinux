# Research: sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/missing-strv-free

Source group: `group-008934-5bd5e0af5ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/halt.input`
- **Purpose:** Seed corpus for `fuzz-systemctl-parse-argv` focused on `halt`-style CLI parsing.
- **Important symbols/config:** NUL-separated argv tokens (`\0`), mixing valid flags (`--halt`, `--poweroff`, `--reboot`, `--force`, `--no-wall`, `-i`, `-h`) plus one invalid tail token (`--invalid`).
- **Dependencies:** `systemctl` argument parser behavior for halt/power actions; fuzz harness that interprets NUL-delimited argument vectors.
- **Integration role:** Baseline coverage for nominal + near-nominal parsing paths and invalid-option rejection in one compact sample.
- **Risks:** If parser semantics change, this seed may become low-value/redundant; only shallowly exercises combinations (no long/hostile lengths).
- **Study notes:** Good “sanity corpus” case; pair with mutation-heavy crash corpus for depth.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/help.input`
- **Purpose:** Broad option dictionary seed to maximize parser branch discovery for generic `systemctl` invocations.
- **Important symbols/config:** Dense list of subcommands/options including short/long variants, key-value flags (`--host=...`, `--preset-mode=...`, `--timestamp=...`), output modes (`json`, `cat`, `short-*`), and toggles.
- **Dependencies:** Full option table in `systemctl` parse logic; enum/string parsers for type/state/output/timestamp/preset modes.
- **Integration role:** High-coverage lexical/semantic seed feeding fuzzer mutations from realistic tokens.
- **Risks:** Contains unusual punctuation variants (`short-full,`, `short-unix,`) that may be intentional fuzz noise or accidental typo; could skew corpus toward parse errors over deeper state transitions.
- **Study notes:** Useful reference for expected option surface; can be mined to build targeted minimization buckets by option family.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/missing-strv-free`
- **Purpose:** Regression/crash reproducer candidate (filename suggests memory-management issue around string-vector freeing).
- **Important symbols/config:** Corrupted command text (`systemcseshutdownl`), malformed separators, partial flags (`#-t`, `type=helpledtl`, `--type=l`, `peleh`), embedded NULs.
- **Dependencies:** Parser error-path cleanup (especially argv/strv lifecycle), invalid token handling, short-option parsing.
- **Integration role:** Guards against reintroduction of prior bug in malformed-input cleanup path.
- **Risks:** Without linked bug metadata, intent is partly opaque; high entropy may reduce debuggability if failure recurs.
- **Study notes:** Track to original issue/CVE/OSS-Fuzz ticket if available; preserve as minimized reproducer if further trimmed.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/oss-fuzz-31055`
- **Purpose:** Large OSS-Fuzz-discovered pathological input, likely a saved reproducer or high-value stress seed.
- **Important symbols/config:** Massive repeated fragments, binary noise, recurring option shards (`--failed`, `-p`, `--ti=µs`, `-P`, `--c`, `--k`, occasional `runlevel`/`shutdown` text), heavy NUL fragmentation.
- **Dependencies:** Robustness of tokenizer, UTF-8/byte handling, bounds checks, allocation/error handling under very large malformed argv streams.
- **Integration role:** Deep stress case for parser resilience and non-crashing behavior under adversarial mutated data.
- **Risks:** Very large seed can slow fuzz iteration throughput; repeated structure may be overly redundant if not minimized.
- **Study notes:** Candidate for corpus minimization while preserving crash signature/coverage edge; keep original for provenance.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/oss-fuzz-31714`
- **Purpose:** OSS-Fuzz input targeting host/machine and boot-loader related options with malformed framing.
- **Important symbols/config:** Includes `--host=USER@HOST`, truncated/partial `--boot-loader-e=help`, many dashes, mixed control bytes.
- **Dependencies:** Option parser for host/transport and boot-loader arguments; parser tolerance to truncated key/value forms.
- **Integration role:** Exercises parsing of structured option values (`USER@HOST`) plus malformed long-option assignment syntax.
- **Risks:** Ambiguity between intended `--boot-loader-entry` vs malformed token means behavior expectations are mostly “must not crash.”
- **Study notes:** Good targeted seed for option-value parsing robustness; useful to compare against clean equivalents.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/oss-fuzz-56915`
- **Purpose:** Extreme-size OSS-Fuzz stress input with long repetitive character runs and sparse option fragments.
- **Important symbols/config:** Repeated backticks/brackets, occasional tokens (`--u`, `-M`, `init`, repeated `--me=`, `--g`, `--boot-loader-e`, `help`), many NULs.
- **Dependencies:** Parser performance and memory safety under degenerate long-token patterns and repeated delimiters.
- **Integration role:** Stresses pathological token lengths/entropy patterns that normal seeds don’t cover.
- **Risks:** Potentially expensive during fuzzing; may hide the minimal trigger if not reduced.
- **Study notes:** Prioritize minimization and dedup against `oss-fuzz-70153`/`31055`; retain if it still adds unique coverage/crash behavior.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/oss-fuzz-70153`
- **Purpose:** Smaller OSS-Fuzz case similar to 56915, likely minimized variant.
- **Important symbols/config:** Contains `--u`, `runleel` (near `runlevel`), `-M`, `-H`, `--boot-loader-e`, `help`, plus bracket/backtick noise and NUL separators.
- **Dependencies:** Subcommand typo handling, host/machine option parse paths, malformed boot-loader option parsing.
- **Integration role:** Compact adversarial seed that may preserve key failure shape with less runtime overhead than larger corpora.
- **Risks:** Misspelled/partial commands may only hit early reject paths if parser hard-fails too soon.
- **Study notes:** Compare coverage with 56915; keep whichever provides unique edges and better exec/sec tradeoff.

### `sources/base-system/systemd/test/fuzz/fuzz-systemctl-parse-argv/shutdown.input`
- **Purpose:** Seed corpus for `shutdown` command argument parsing.
- **Important symbols/config:** Valid shutdown flags (`--halt`, `--poweroff`, `--reboot`, `--no-wall`, `-c`, `--show`, `-K`, `--kexec`, `-a`, `-f`, `-F`, `-t ARG`) plus `--invalid`.
- **Dependencies:** `shutdown` compatibility parsing within `systemctl` frontend and option conflict/validation logic.
- **Integration role:** Baseline deterministic coverage for shutdown-specific option table and invalid-option handling.
- **Risks:** Limited combinatorial depth; mostly token-level validity, not semantic scheduling/time parsing complexity.
- **Study notes:** Good companion to `halt.input`; consider adding time argument variants if not covered elsewhere in corpus.

