# Research: sources/base-system/nftables/tests/py/nft-test.py

Source group: `group-004191-599fc096cf4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/py/README`

- **Purpose**
  - Defines the Python regression test model for `nftables`: validate rule add path (CLI/parser/eval/netlink) and rule list path (kernel/netlink parse/text output), then compare round-trip consistency.
  - Documents test data formats and expected artifacts (`.t`, `.payload`, `.json`, `.json.output`).

- **Important symbols/configuration**
  - Test line prefixes:
  - `:` chain definition
  - `*` table/family binding
  - rule lines with `;` fields: `rule ; expected(ok|fail) ; expected_output(optional)`
  - `-` broken/expected-fix rule (run with `-e`)
  - `!` set definition
  - `?` set element insertion
  - `#` comment
  - JSON mode (`-j`) expects per-rule mappings in `example.t.json`; output diffs can be captured in `example.t.json.output`.
  - Payload mode compares netlink payload against `example.t.payload` (or family-specific variants).

- **Dependencies**
  - `nft-test.py` runner behavior and command-line options.
  - Existing nftables runtime behavior and stable rule/list normalization semantics.

- **Integration role**
  - Serves as authoritative spec for writing and maintaining test fixtures under family folders (`ip`, `ip6`, `inet`, `arp`, `bridge`, `any`).
  - Defines `.got` file workflow for capturing missing/changed expected artifacts.

- **Risks**
  - Fixture drift: stale payload/JSON expectations can hide real regressions or create noisy failures.
  - Output normalization differences (input vs listed output) require explicit expected-output files; missing these causes repeated warning churn.
  - Family coverage assumptions can be misapplied if fixture is placed in wrong directory.

- **Study notes**
  - Treat this README as grammar + workflow contract for `.t` and companion files.
  - When triaging failures, first classify: parser/add failure, listing mismatch, payload mismatch, or JSON equivalence mismatch.

---

### FILE: `sources/base-system/nftables/tests/py/nft-test.py`

- **Purpose**
  - End-to-end Python test harness for nftables rule regression, including:
  - setup/teardown of tables/chains/sets/objects,
  - command execution through `libnftables` Python binding,
  - text output comparison,
  - optional JSON input/output and schema validation,
  - payload-bytecode comparison against recorded fixtures.

- **Important symbols/configuration**
  - Globals/state: `table_list`, `chain_list`, `all_set`, `obj_list`, `log_file`, `signal_received`, `auto_delete`.
  - Data classes: `Chain`, `Table`, `Set`, `Obj`.
  - Core execution path:
  - `main()` parses args, loads `Nftables(sofile=...)`, gathers `.t` files, runs `run_test_file()`.
  - `run_test_file()` parses line prefixes and dispatches to `table_process`, `chain_process`, `set_process`, `obj_process`, `rule_add`.
  - `rule_add()` is the central validator: add rule, compare payload, compare listed rule, optionally replay normalized output, optionally run JSON-mode checks.
  - Output/payload helpers: `output_clean`, `payload_find_expected`, `payload_check`, `payload_record`, `json_find_expected`, `json_dump_normalize`, `json_validate`.
  - Isolation: `spawn_netns()` tries Python `unshare`, else re-execs with `unshare -n`; can be disabled with `--no-netns`.
  - CLI toggles: `-e` broken tests, `-f` keep testing families after failures, `-j/-J` JSON on/off, `-s/-S` schema on/off, `-l/--host` library selection, `-k` keep log.

- **Dependencies**
  - `nftables` Python module from `../../py/src`, specifically `Nftables.cmd()` and toggles (`set_json_output`, `set_debug`, `set_stateless_output`, etc.).
  - Root privileges (`uid == 0`) and optionally Linux `unshare`.
  - Built library default path `src/.libs/libnftables.so.1` unless overridden.

- **Integration role**
  - Acts as compatibility and regression gate between textual nft syntax, JSON syntax, kernel/netlink payload generation, and listing serialization.
  - Consumes fixture ecosystem documented in README (`.t`, `.payload`, `.json`, `.json.output`) and writes `.got` artifacts on mismatch/missing data.

- **Risks**
  - Heavy mutable global state; ordering/leak issues can affect later tests if cleanup paths fail.
  - `map_add()` has no explicit success return at end (can yield `None`), which can skew callers expecting `0/-1`.
  - `set_delete()` iterates `all_set.keys()` while deleting per-table content; multi-table behavior depends on shared `all_set` naming.
  - Broad `except:` blocks suppress root-cause details (file IO, namespace spawn, payload/json loads).
  - `output_clean()` uses fragile string slicing for rule extraction; nested formatting changes may create false mismatches.
  - Signal handling is cooperative (`signal_received` checked in loop), so interruption latency depends on current operation.

- **Study notes**
  - For future maintenance, focus on `rule_add()` first; it contains most logic branches and regression semantics.
  - Validate return-value consistency across add/process helpers (`set_add`, `map_add`, `obj_add`) to avoid silent pass/fail distortion.
  - If extending fixture grammar, update both README and parser branches in `run_test_file()` together.

