# Research: sources/base-system/nftables/tests/shell/testcases/listing/0021ruleset_json_terse_0

Source group: `group-004224-0ebaf009b91e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/listing/0001ruleset_0`
- **Purpose:** Smoke test that `list ruleset` has something to list after creating one table.
- **Important symbols/config:** `set -e`; `$NFT add table test`.
- **Dependencies:** Harness-provided `$NFT`; nftables kernel/userspace support.
- **Integration role:** Baseline setup for listing behavior; validates minimal non-empty ruleset state.
- **Risks:** No explicit assertion in-file; relies on harness’ expected-output mechanism.
- **Study notes:** Compare with later files that add explicit `GET/EXPECTED` diffs.

### `sources/base-system/nftables/tests/shell/testcases/listing/0002ruleset_0`
- **Purpose:** Verify empty ruleset listing is empty.
- **Important symbols/config:** `EXPECTED=""`; `set -e`.
- **Dependencies:** Harness likely compares command output to `EXPECTED`.
- **Integration role:** Empty-state counterpart to `0001`.
- **Risks:** No explicit command invocation here; strong coupling to external test driver semantics.
- **Study notes:** Good example of declarative test style used in this suite.

### `sources/base-system/nftables/tests/shell/testcases/listing/0003table_0`
- **Purpose:** Confirm `list table` output exact formatting/content for a single table.
- **Important symbols/config:** `EXPECTED="table ip test { ... }"`; two command variants (`list table test` and `list table ip test`).
- **Dependencies:** `$NFT`, `$DIFF`, process substitution support in shell.
- **Integration role:** Validates both shorthand and family-qualified table lookup.
- **Risks:** String-exact comparisons are sensitive to formatting/output changes.
- **Study notes:** Useful reference for canonical table rendering.

### `sources/base-system/nftables/tests/shell/testcases/listing/0004table_0`
- **Purpose:** Ensure listing one table excludes other tables.
- **Important symbols/config:** Creates `test` and `test2`; checks only `test` appears.
- **Dependencies:** `$NFT`, `$DIFF`.
- **Integration role:** Scoping/filtering correctness for table-level listing.
- **Risks:** Doesn’t assert absence explicitly beyond full-string match.
- **Study notes:** Minimal regression test for over-broad list output.

### `sources/base-system/nftables/tests/shell/testcases/listing/0005ruleset_ip_0`
- **Purpose:** Validate `list ruleset ip` family filtering.
- **Important symbols/config:** Creates tables in `ip`, `ip6`, `inet`, `arp`, `bridge`; expects only `ip`.
- **Dependencies:** Multi-family nftables support.
- **Integration role:** Family filter correctness for ruleset listing.
- **Risks:** Assumes deterministic family filtering and stable formatting.
- **Study notes:** Pattern repeated across next four files for each family.

### `sources/base-system/nftables/tests/shell/testcases/listing/0006ruleset_ip6_0`
- **Purpose:** Validate `list ruleset ip6` filter.
- **Important symbols/config:** Same setup matrix; expects only `table ip6 test`.
- **Dependencies:** `$NFT`, `$DIFF`.
- **Integration role:** IPv6-family coverage.
- **Risks:** Same output-string fragility.
- **Study notes:** Combined with 0005/7/8/9 gives complete family filter set.

### `sources/base-system/nftables/tests/shell/testcases/listing/0007ruleset_inet_0`
- **Purpose:** Validate `list ruleset inet`.
- **Important symbols/config:** Expected only `table inet test`.
- **Dependencies:** nft `inet` family availability.
- **Integration role:** Mixed-family (`inet`) filter behavior.
- **Risks:** Tight output matching.
- **Study notes:** Confirms `inet` treated distinctly from `ip`/`ip6`.

### `sources/base-system/nftables/tests/shell/testcases/listing/0008ruleset_arp_0`
- **Purpose:** Validate `list ruleset arp`.
- **Important symbols/config:** Expected only `table arp test`.
- **Dependencies:** ARP family support.
- **Integration role:** Non-IP family listing coverage.
- **Risks:** Environment may vary if ARP family unsupported.
- **Study notes:** Helps detect family enum/filter regression.

### `sources/base-system/nftables/tests/shell/testcases/listing/0009ruleset_bridge_0`
- **Purpose:** Validate `list ruleset bridge`.
- **Important symbols/config:** Expected only `table bridge test`.
- **Dependencies:** Bridge family support.
- **Integration role:** Final family-filter case for ruleset listing.
- **Risks:** Platform-specific bridge support differences.
- **Study notes:** Completes per-family listing matrix.

### `sources/base-system/nftables/tests/shell/testcases/listing/0010sets_0`
- **Purpose:** Verify `list sets` returns all named sets across families/tables with attributes.
- **Important symbols/config:** Rich `EXPECTED` includes type and `flags constant`; multiple `add set` calls.
- **Dependencies:** Support for set types (`ipv4_addr`, `icmpv6_type`, `inet_service`), families, flags.
- **Integration role:** Broad coverage of set listing serialization.
- **Risks:** Ordering assumptions across tables/sets; formatting-sensitive.
- **Study notes:** Good fixture for studying canonical set dump ordering.

### `sources/base-system/nftables/tests/shell/testcases/listing/0011sets_0`
- **Purpose:** Ensure `list sets` excludes anonymous sets created implicitly in rules.
- **Important symbols/config:** Adds rules with inline literals (`{123,321}`, IP sets); expects empty table bodies.
- **Dependencies:** Anonymous set creation behavior in rule parser.
- **Integration role:** Prevents leakage of internal/anonymous objects in user listing.
- **Risks:** Depends on stable anonymous-set policy.
- **Study notes:** Key semantic distinction: named vs anonymous objects.

### `sources/base-system/nftables/tests/shell/testcases/listing/0012sets_0`
- **Purpose:** Verify `list sets inet` family filter on set listings.
- **Important symbols/config:** Same multi-family setup as 0010, expects only `inet filter` sets.
- **Dependencies:** Family-filtered set list implementation.
- **Integration role:** Filtered variant of global set listing.
- **Risks:** Output ordering/format coupling.
- **Study notes:** Pair with 0010 to isolate filter logic from serialization logic.

### `sources/base-system/nftables/tests/shell/testcases/listing/0013objects_0`
- **Purpose:** Create several stateful objects and gate test on optional feature availability.
- **Important symbols/config:** Adds `quota`, `ct helper`, optional `ct timeout`/`ct expectation`; env gates `NFT_TEST_HAVE_cttimeout`, `NFT_TEST_HAVE_ctexpect`; exits `77` on partial skip.
- **Dependencies:** Conntrack object support; harness semantics for skip code `77`.
- **Integration role:** Feature-presence probe and object creation precondition check.
- **Risks:** Partial execution before skip may leave state if harness isolation is weak.
- **Study notes:** Illustrates robust conditional testing for kernel/userspace capability variance.

### `sources/base-system/nftables/tests/shell/testcases/listing/0014objects_0`
- **Purpose:** Ensure quota listing can be scoped globally and by explicit object path.
- **Important symbols/config:** `list quotas` and `list quota test https-quota` both expected identical output.
- **Dependencies:** Quota object support; `$DIFF`.
- **Integration role:** Validates object-type and object-instance listing entrypoints.
- **Risks:** Table naming (`test`/`test-ip`) checks non-matching table exclusion only indirectly.
- **Study notes:** Confirms singular/plural list command consistency for quotas.

### `sources/base-system/nftables/tests/shell/testcases/listing/0015dynamic_0`
- **Purpose:** Validate listing of a dynamic+timeout set with concatenated key type.
- **Important symbols/config:** Loads ruleset via heredoc; expects `flags dynamic,timeout` and long concatenated `type`; flushes set at end.
- **Dependencies:** Parser for concatenations and dynamic sets.
- **Integration role:** Coverage for advanced set metadata rendering.
- **Risks:** Exact formatting of concatenated type string may change across versions.
- **Study notes:** Useful specimen for composite-key set syntax.

### `sources/base-system/nftables/tests/shell/testcases/listing/0016anonymous_0`
- **Purpose:** Verify anonymous auto-generated set/map identifiers (`__set0`, `__map0`) are not listable/flushable as normal named objects.
- **Important symbols/config:** Checks non-zero exit codes from `list/flush`; manual `ret` handling.
- **Dependencies:** nft anonymous object naming internals.
- **Integration role:** Enforces encapsulation of implicit objects.
- **Risks:** One bug-like detail: after `list map`, `ret` is not updated before check, so that check may be stale.
- **Study notes:** Good candidate for hardening due to exit-code handling inconsistency.

### `sources/base-system/nftables/tests/shell/testcases/listing/0017objects_0`
- **Purpose:** Validate listing of map with `counter` data type after flush.
- **Important symbols/config:** Map type `ipv4_addr : counter`; `flush map` before `list map`.
- **Dependencies:** Stateful map support with `counter` value type.
- **Integration role:** Object listing for non-scalar map payload types.
- **Risks:** Relies on flush preserving map definition.
- **Study notes:** Distinguishes metadata listing from element/state listing.

### `sources/base-system/nftables/tests/shell/testcases/listing/0018data_0`
- **Purpose:** Validate listing of regular data map (`ipv4_addr : ipv4_addr`) post-flush.
- **Important symbols/config:** Same pattern as 0017 with scalar value type.
- **Dependencies:** Map object support.
- **Integration role:** Baseline data-map listing coverage.
- **Risks:** Formatting-sensitive comparison.
- **Study notes:** Pair with 0017 for value-type coverage breadth.

### `sources/base-system/nftables/tests/shell/testcases/listing/0019set_0`
- **Purpose:** Validate named set listing after flush.
- **Important symbols/config:** Set type `ipv4_addr`; `flush set` then `list set`.
- **Dependencies:** Set object persistence after flush.
- **Integration role:** Basic set-object listing correctness without elements.
- **Risks:** Assumes empty-set serialization stable.
- **Study notes:** Mirrors 0018/0017 single-object pattern for sets.

### `sources/base-system/nftables/tests/shell/testcases/listing/0020flowtable_0`
- **Purpose:** Verify listing of specific flowtables and filtered flowtable collections, including interface-dependent entries.
- **Important symbols/config:** `FLOWTABLES`, `RULESET`, multiple `EXPECTED*`; dummy interface `d0`; cleanup traps; conditional cleanup with `NFT_TEST_HAVE_ifname_based_hooks`.
- **Dependencies:** Flowtable support, `ip link`, dummy netdev creation permissions.
- **Integration role:** Complex coverage for flowtable listing filters (`family`, `table`, `name`) and runtime devices.
- **Risks:** External side effects on interfaces; environment capability variance; relies on cleanup correctness.
- **Study notes:** High-value integration test crossing nft + netdevice lifecycle.

### `sources/base-system/nftables/tests/shell/testcases/listing/0021ruleset_json_terse_0`
- **Purpose:** Ensure terse JSON ruleset listing (`-j -t`) omits set elements.
- **Important symbols/config:** Adds set elements containing `192.168.*`; grep fails if found; gated by `NFT_TEST_HAVE_json` with skip `77`.
- **Dependencies:** JSON output support; grep.
- **Integration role:** Verifies parity of terse behavior in JSON mode.
- **Risks:** Negative grep only checks one pattern, not full structural correctness.
- **Study notes:** Focused regression for data-suppression semantics.

### `sources/base-system/nftables/tests/shell/testcases/listing/0022terse_0`
- **Purpose:** Validate terse (`-t`) vs non-terse listing for ruleset and specific set in plain text.
- **Important symbols/config:** One ruleset with interval set + elements + chain rule; compares full output and terse output variants.
- **Dependencies:** Terse listing mode implementation.
- **Integration role:** Canonical end-to-end check that terse hides elements but preserves structure/rules.
- **Risks:** String-exact output heavily version-sensitive.
- **Study notes:** Central reference for intended terse semantics.

### `sources/base-system/nftables/tests/shell/testcases/listing/cache_filters`
- **Purpose:** Validate list-cache filtering paths via netlink debug output for ruleset/chains/sets/flowtables.
- **Important symbols/config:** `fail()` helper; `--debug=netlink`; positive/negative grep assertions for family/table filters.
- **Dependencies:** Netlink debug text format, grep, shell pipefail behavior assumptions.
- **Integration role:** Low-level regression guard for cache filter correctness.
- **Risks:** Debug-string based assertions can break on message wording changes.
- **Study notes:** Strong signal test for internal query scoping, not user-facing formatting.

### `sources/base-system/nftables/tests/shell/testcases/listing/meta_time`
- **Purpose:** Verify timezone-aware decode/print behavior for `meta hour` ranges.
- **Important symbols/config:** temp files + `check_decode()`; adds hour rules under different `TZ`; checks wrap-around (`UTC+1`, `UTC-1`), named TZ (`EADT`), and define-variable expansion with `--debug=eval`.
- **Dependencies:** `mktemp`, `diff`, TZ handling, feature gate `NFT_TEST_HAVE_meta_time`.
- **Integration role:** Deep semantic test for parser/evaluator/display consistency of time metadata.
- **Risks:** TZ database/environment differences can affect portability; assumes stable ordering of listed rules.
- **Study notes:** One of the most nuanced tests here; excellent for understanding time normalization behavior.

### `sources/base-system/nftables/tests/shell/testcases/listing/reset_objects`
- **Purpose:** Validate `reset` commands for quotas/counters return pre-reset state and that subsequent listing shows reset state.
- **Important symbols/config:** `load_ruleset`, `check_list_quota`, `check_list_counter`; tests plural/singular and family-scoped reset forms.
- **Dependencies:** Support for quota/counter reset operations; `$DIFF`.
- **Integration role:** State-transition correctness test (observe old value on reset, then zeroed/cleared state on list).
- **Risks:** Assumes deterministic object order and formatting; many repeated flush/reload steps increase maintenance surface.
- **Study notes:** Important behavioral contract for operational tooling that depends on reset semantics.

