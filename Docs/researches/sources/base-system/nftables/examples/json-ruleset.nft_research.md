# Research: sources/base-system/nftables/examples/json-ruleset.nft

Source group: `group-004163-c7b14c6ab6e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/examples/.gitignore`
- **Purpose:** Keeps example build artifacts and libtool/autotools byproducts out of version control.
- **Important entries:** `/.deps/`, `/.libs/`, `/nft-buffer`, `/nft-json-file`, `/*.o`.
- **Dependencies/assumptions:** Implies local builds produce object files and two example binaries in this directory.
- **Integration role:** Supports clean source tree for `examples/` while allowing quick ad-hoc compilation of sample programs.
- **Risks:** Pattern `/*.o` ignores all object files at this directory root; intentional here but broad if additional tracked `.o` files were ever desired.
- **Study notes:** Confirms these examples are meant to be compiled in-place, not through a separate out-of-tree build by default.

## `sources/base-system/nftables/examples/json-ruleset.nft`
- **Purpose:** JSON-formatted nftables transaction that flushes existing IPv4 ruleset state, creates table/chain, and adds a counter rule.
- **Important symbols/config:**
  - Top-level `"nftables"` command array.
  - `flush ruleset` scoped to `"family": "ip"`.
  - Table `"x"` and chain `"y"` with `type=filter`, `hook=input`, `prio=0`, `policy=accept`.
  - Rule expression list containing `counter` initialized with zeroed packet/byte values.
- **Dependencies:** Consumed by libnftables JSON input path (`nft_run_cmd_from_filename` with JSON output mode enabled in sample C code).
- **Integration role:** Serves as test/demo input for `nft-json-file.c`, showing declarative JSON API parity with CLI-style commands.
- **Risks:** Includes a flush operation; running it can remove existing IPv4 nft rules in the target namespace/environment.
- **Study notes:** Useful minimal specimen for command ordering and schema shape (`table` before `chain`, then `rule`).

## `sources/base-system/nftables/examples/nft-buffer.c`
- **Purpose:** Demonstrates creating and executing nftables commands from an in-memory command buffer via libnftables.
- **Important symbols/config:**
  - `const char ruleset[]` with semicolon-delimited commands.
  - `nft_ctx_new(0)` context creation.
  - `nft_run_cmd_from_buffer(ctx, ruleset)` for atomic multi-command apply.
  - Follow-up `nft_run_cmd_from_buffer(ctx, "list ruleset")` to inspect result.
- **Dependencies:** `libnftables` (`<nftables/libnftables.h>`), standard C runtime; linked with `-lnftables`.
- **Integration role:** API usage example for embedding nft operations inside C programs without shelling out.
- **Risks:**
  - Uses `flush ruleset;` which is destructive to existing rules.
  - Error handling only logs generic failures; does not retrieve detailed parser/runtime diagnostics.
  - Returns `EXIT_SUCCESS` even after command failures.
- **Study notes:** The comment explicitly states atomic apply semantics for the buffer, making this a reference for transactional command batching.

## `sources/base-system/nftables/examples/nft-json-file.c`
- **Purpose:** Demonstrates executing nftables rules from a JSON file through libnftables.
- **Important symbols/config:**
  - `nft_ctx_output_set_flags(ctx, NFT_CTX_OUTPUT_JSON)` to use JSON mode.
  - `nft_run_cmd_from_filename(ctx, "json-ruleset.nft")` to load/apply file-defined commands.
  - `nft_run_cmd_from_buffer(ctx, "list ruleset")` for post-apply output.
- **Dependencies:** `libnftables`, local presence of `json-ruleset.nft`, standard C runtime; linked with `-lnftables`.
- **Integration role:** Complements `nft-buffer.c` by showing file-based, JSON-driven integration path.
- **Risks:**
  - Hardcoded relative filename; fails if working directory differs.
  - Same destructive behavior risk inherited from JSON content (`flush ruleset`).
  - Same minimal error handling and unconditional success exit pattern.
- **Study notes:** Good starting template for applications that want externalized ruleset definitions instead of hardcoded command strings.

