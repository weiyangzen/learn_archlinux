# Research: sources/base-system/nftables/tests/shell/testcases/flowtable/0012flowtable_variable_0

Source group: `group-004218-0143e1d7b956`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `0001flowtable_0`
- **Purpose**: Verifies parser/load path for a minimal `inet` flowtable and a chain rule referencing it (`flow add @f`) via `nft -f` stdin.
- **Important symbols/config**: `EXPECTED` ruleset string; `hook ingress priority 10`; `devices = { lo }`; chain `c`.
- **Dependencies**: `$NFT` test harness variable; nftables flowtable support.
- **Integration role**: Baseline smoke test that flowtable declaration + reference can be committed as one ruleset.
- **Risks**: Only checks command success, not semantic runtime behavior or packet offload.
- **Study notes**: Good canonical syntax sample for embedded ruleset loading with heredoc.

### `0002create_flowtable_0`
- **Purpose**: Distinguishes `add` vs `create` semantics when object already exists.
- **Important symbols/config**: `add table t`; `add flowtable t f ...`; `create flowtable t f ...` expected to fail; second `add flowtable` at end.
- **Dependencies**: `$NFT`; stderr redirection for expected failure path.
- **Integration role**: Guards idempotency/error semantics in object lifecycle APIs.
- **Risks**: Final `add flowtable` appears to re-add existing flowtable and may rely on nuanced `add` behavior.
- **Study notes**: `create` should fail on existence; this is the key assertion.

### `0003add_after_flush_0`
- **Purpose**: Ensures flowtable can be recreated after `flush ruleset`.
- **Important symbols/config**: table `x`, flowtable `y`, `flush ruleset`, recreate same names.
- **Dependencies**: `$NFT`.
- **Integration role**: Validates full ruleset flush properly clears flowtable state.
- **Risks**: No post-condition listing; success inferred from exit code only.
- **Study notes**: Useful lifecycle regression check for cleanup paths.

### `0004delete_after_add_0`
- **Purpose**: Basic create-then-delete flowtable lifecycle.
- **Important symbols/config**: `add flowtable x y ...`; `delete flowtable x y`.
- **Dependencies**: `$NFT`.
- **Integration role**: Minimal delete-path sanity test.
- **Risks**: Does not verify absence afterward (`list` not checked).
- **Study notes**: Pure command success/return-code test.

### `0005delete_in_use_1`
- **Purpose**: Confirms deleting a flowtable referenced by a rule is rejected.
- **Important symbols/config**: chain `x`; rule `flow add @y`; delete should fail (`|| exit 0`).
- **Dependencies**: `$NFT`.
- **Integration role**: Enforces reference integrity / in-use protection.
- **Risks**: If delete unexpectedly succeeds, test fails with explicit message.
- **Study notes**: Inverse test pattern (success means command failed as expected).

### `0006segfault_0`
- **Purpose**: Regression guard: invalid `add flowtable` syntax must return error, not crash.
- **Important symbols/config**: two malformed commands; checks `[[ $? -eq 1 ]]`.
- **Dependencies**: `$NFT`; shell status checks.
- **Integration role**: Hardens parser error handling around flowtable grammar.
- **Risks**: Assumes specific exit code `1`; behavior changes in exit code policy could false-fail.
- **Study notes**: Focus is process stability under bad input.

### `0007prio_0`
- **Purpose**: Tests accepted priority expression offsets around `filter`.
- **Important symbols/config**: helper `format_offset`; offsets `-11 -10 0 10 11`; `priority filter <offset>`.
- **Dependencies**: `$NFT`; bash arithmetic/function.
- **Integration role**: Validates parser acceptance for named-priority arithmetic forms.
- **Risks**: No explicit expected-fail boundaries; only checks these inputs succeed.
- **Study notes**: Demonstrates string formatting needed for `+N` vs `-N` vs no suffix.

### `0008prio_1`
- **Purpose**: Ensures invalid priority names for flowtables are rejected.
- **Important symbols/config**: loop over `raw mangle dstnar security srcnat out dummy`; failure expected for each.
- **Dependencies**: `$NFT`.
- **Integration role**: Negative coverage for priority namespace restrictions.
- **Risks**: Includes `dstnar` token (possibly typo-like); test intent is still rejection.
- **Study notes**: Another inverse pattern: any successful add is a failure.

### `0009deleteafterflush_0`
- **Purpose**: Verifies flowtable can be deleted after flushing chain rules that reference it.
- **Important symbols/config**: chain `y`; rule `flow add @f`; `flush chain x y`; then `delete flowtable x f`.
- **Dependencies**: `$NFT`.
- **Integration role**: Checks dependency release when referencing rules are removed.
- **Risks**: No explicit assertion that chain flush removed all refs besides command success.
- **Study notes**: Complements `delete_in_use` with positive path after unreference.

### `0010delete_handle_0`
- **Purpose**: Tests deletion by numeric handle instead of name.
- **Important symbols/config**: `-a list ruleset | awk '/flowtable f/ { print $NF }'` to capture handle; `delete flowtable ... handle $FH`; exact ruleset diff.
- **Dependencies**: `$NFT`, `awk`, `$DIFF`.
- **Integration role**: Validates handle-based object addressing and output consistency.
- **Risks**: Handle extraction tied to output format and awk field position.
- **Study notes**: Stronger assertion than most tests due to full expected/actual comparison.

### `0011deleteafterflush_0`
- **Purpose**: Same lifecycle as `0009`, but with multiple protocol-specific flow rules.
- **Important symbols/config**: two rules (`tcp`, `udp`) both `flow add @f`; flush chain; delete flowtable.
- **Dependencies**: `$NFT`.
- **Integration role**: Confirms all references are cleared by chain flush, not just single-rule case.
- **Risks**: Still exit-code only validation.
- **Study notes**: Multi-reference variant improves regression coverage.

### `0012flowtable_variable_0`
- **Purpose**: Validates variable/define expansion in flowtable `devices` field, including nested defines and list/string forms, with `counter`.
- **Important symbols/config**: feature guard comment `NFT_TEST_HAVE_flowtable_counter`; functions `ft_deldev`, `iface_cleanup`; dummy interfaces `dummy0/1`; four ruleset variants (`filter1..4`) using `define`.
- **Dependencies**: `$NFT`, `ip` command, trap cleanup, optional `NFT_TEST_HAVE_ifname_based_hooks`.
- **Integration role**: Parser + runtime test for device-set expression handling and dynamic device presence.
- **Risks**: Environment-sensitive (interface creation privileges, feature flags); cleanup depends on optional hook capability.
- **Study notes**: Rich syntax reference for `define` usage in `devices = ...` with escaped `$`.

### `0013addafterdelete_0`
- **Purpose**: Ensures same flowtable can be re-added in same transaction stream after explicit delete.
- **Important symbols/config**: first ruleset creates flowtable `f`; second input starts with `delete flowtable ...` then recreates table block.
- **Dependencies**: `$NFT`.
- **Integration role**: Exercises delete/recreate sequencing and parser state reset.
- **Risks**: No content diff check; relies on parser/apply success.
- **Study notes**: Useful for transactional scripts that mutate then re-declare objects.

### `0014addafterdelete_0`
- **Purpose**: Recreate flowtable after deleting dependent rule first, then flowtable; new version adds `counter`.
- **Important symbols/config**: feature guard for flowtable counter; chain `y` with `flow add @f counter`; `delete rule ... handle 3`; `delete flowtable`; re-add with `counter`.
- **Dependencies**: `$NFT`; handle-based rule deletion assumption.
- **Integration role**: Validates ordered teardown of dependencies before flowtable replacement.
- **Risks**: Hardcoded rule handle `3` may be brittle if handle assignment changes.
- **Study notes**: Captures practical migration pattern: drop refs -> drop object -> recreate enhanced object.

### `0015destroy_0`
- **Purpose**: Tests `destroy flowtable` semantics (non-error on missing object, delete existing object).
- **Important symbols/config**: feature guard `NFT_TEST_HAVE_destroy`; dummy interface setup/cleanup; `destroy flowtable t f` before and after creation.
- **Dependencies**: `$NFT`, `ip`, trap.
- **Integration role**: Covers newer destroy API behavior and tolerance for absent targets.
- **Risks**: Includes an unusual second `add flowtable t f { devices = { dummy1 } ; }` form without hook/priority context shown.
- **Study notes**: Distinguishes `destroy` behavior from strict `delete` behavior.

### `0016name_based_hook_0`
- **Purpose**: Validates interface-name pattern hooks (`foo*`) for flowtable and dynamic hook updates as links appear/disappear.
- **Important symbols/config**: feature guards `NFT_TEST_HAVE_ifname_based_hooks`, `NFT_TEST_HAVE_list_hooks_flowtable_info`; `ftspec`; checks via `nft list hooks`; adds/deletes `foo1`; stress adds `foo0..foo99`.
- **Dependencies**: `$NFT`, `ip`, `grep`, arithmetic loop.
- **Integration role**: Tests integration between nftables flowtable device patterns and netdevice lifecycle.
- **Risks**: Leaves many dummy interfaces at end (no cleanup in script); could affect shared test environments.
- **Study notes**: Strong behavioral coverage: existing iface match, dynamic attach/detach, and scale count assertions.

