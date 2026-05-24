# Research: sources/base-system/systemd/test/fuzz/fuzz-journald-audit/basic

Source group: `group-008919-2326d9ba06cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-journald-audit/basic`

- **Purpose:** Seed input for `fuzz-journald-audit` representing a plausibly valid Linux audit log line, likely used as a baseline corpus case.
- **Important symbols/configuration:**  
  `audit(1542398162.211:744):` header format, key-value fields (`pid`, `uid`, `auid`, `ses`, `subj`), and quoted `msg='...'` payload with PAM details (`op=PAM:accounting`, `grantors=...`, `acct=...`, `exe=...`, `res=success`).
- **Dependencies:** Implies parser expectations from Linux audit message syntax and journald audit ingestion/parsing code paths.
- **Integration role:** Provides a “known-good-ish” structured sample in the fuzz corpus so mutations can explore nearby parser states from realistic input.
- **Risks:** Contains many delimiters (`()`, `:`, quotes, commas, `=`) that can expose tokenization bugs when mutated; SELinux context (`subj=...`) and quoted payload boundaries are common fragility points.
- **Study notes:** Good reference specimen for expected field layout and ordering when comparing parser behavior against malformed variants.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-journald-audit/crash`

- **Purpose:** Crash-triggering or regression corpus case for `fuzz-journald-audit`, preserving a malformed variant that previously caused failure.
- **Important symbols/configuration:**  
  Starts with `audit(1542398162.211:744) pid=...` (notably missing the `:` after `)` seen in `basic`), then otherwise similar key-value and `msg='...'` content.
- **Dependencies:** Same audit/journald parser path as `basic`, but specifically exercises error handling and recovery for near-valid syntax deviations.
- **Integration role:** Guards against reintroducing parser crashes by pinning a historically dangerous input in the fuzz corpus.
- **Risks:** Near-valid structure can bypass simplistic validation and reach deeper parsing logic; missing delimiter around header boundary is a classic state-machine edge case.
- **Study notes:** Compare directly against `basic`; the minimal structural delta suggests delimiter-handling robustness is a key area to inspect in the parser.

