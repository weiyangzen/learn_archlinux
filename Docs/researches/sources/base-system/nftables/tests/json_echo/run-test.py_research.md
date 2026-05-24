# Research: sources/base-system/nftables/tests/json_echo/run-test.py

Source group: `group-004188-ec576ba5f33d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/json_echo/run-test.py`

### Purpose
End-to-end test runner for libnftables JSON echo behavior. It verifies that object handles returned in echoed `add` operations match handles later visible via `list ruleset`, and that re-adding renamed objects yields different handles.

### Important Symbols / Configuration
- `Nftables(sofile=args.library)`: binds test to a specific shared library (`src/.libs/libnftables.so.1` by default, or host lib via `--host`).
- `nftables.set_echo_output(True)`: enables echo output, which is central to the test assertions.
- Command JSON templates:
  - `flush_ruleset`, `list_ruleset`
  - `add_table`, `add_chain`, `add_set`, `add_rule`, `add_counter`, `add_quota`
- Helper functions:
  - `do_command()`: wraps `json_cmd`, normalizes single vs multi-command calls.
  - `do_list_ruleset()`: temporarily disables echo output for clean state listing.
  - `get_handle(output, search)`: extracts `handle` from `add`/`insert` responses by matching key fields.
- CLI args:
  - `--host`: use installed `libnftables.so.1`
  - `--library`: explicit `.so` path override
- Environment guard:
  - Requires root (`os.getuid() == 0`), exits `77` otherwise.

### Dependencies
- Python stdlib: `sys`, `os`, `json`, `argparse`
- Project Python binding: `from nftables import Nftables` via `../../py/`
- Runtime dependency on libnftables shared object and kernel nftables support.

### Integration Role
Part of nftables test suite validating API contract between JSON command execution and echoed metadata. It checks both:
- single-command behavior per object type
- multi-command batch behavior (`add_multi`)  
This helps catch regressions in handle assignment/reporting across libnftables and JSON output paths.

### Risks / Fragility
- Mutates shared command dicts in-place (adds/removes `handle`, renames objects), which is compact but brittle if test flow changes.
- `get_handle()` assumes specific output structure (`output["nftables"]`, `add`/`insert` keys, presence of `handle`).
- Root requirement and direct `flush ruleset` make it unsuitable for unprivileged or shared environments.
- Likely typo in help text: `"libntables.so"` vs `libnftables.so`.

### Study Notes
- Good reference for expected JSON shapes for table/chain/set/rule/counter/quota operations.
- Demonstrates toggling echo mode to separate echoed command output from authoritative ruleset listing.
- Encodes an important semantic expectation: handles are stable for persisted objects and change for newly created ones (including renamed re-additions).

