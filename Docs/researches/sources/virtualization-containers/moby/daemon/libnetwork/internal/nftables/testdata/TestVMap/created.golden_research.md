# Research: sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/testdata/TestVMap/created.golden

Source group: `group-032565-b8bf29a362fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/testdata/TestVMap/created.golden`

- **Purpose**: Golden fixture for `TestVMap` representing the expected nftables ruleset after creating a verdict map.
- **Important symbols/configuration**:
  - `table ip6 this_is_a_table`: IPv6 nftables table under test.
  - `map this_is_a_vmap`: named verdict map.
  - `type ifname : verdict`: key is interface name, value is nft verdict.
  - `elements = { "eth0" : return, "eth1" : drop }`: two explicit behavior mappings.
- **Dependencies**:
  - Consumed by test harness that compares rendered nft output against this exact text.
  - Implicitly depends on nftables syntax and libnetwork nft rendering logic.
- **Integration role**:
  - Verifies that libnetwork’s internal nftables layer emits the expected map declaration and entries for IPv6 context.
- **Risks**:
  - Golden-text brittleness: formatting/whitespace changes can fail tests even if semantics are unchanged.
  - Narrow coverage: only two interfaces and two verdicts (`return`, `drop`).
  - Family-specific: validates `ip6` path only.
- **Study notes**:
  - Use this to trace how verdict maps are modeled in code and serialized.
  - Cross-check with `TestVMap` implementation to see whether order stability of `elements` is guaranteed.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/internal/nftables/testdata/TestVMap/deleted.golden`

- **Purpose**: Golden fixture for `TestVMap` representing expected ruleset after deleting the map.
- **Important symbols/configuration**:
  - `table ip6 this_is_a_table {}` remains, with no `map` block.
- **Dependencies**:
  - Used by the same golden-comparison test flow as the created fixture.
  - Depends on delete-path behavior in libnetwork nftables code.
- **Integration role**:
  - Confirms cleanup behavior: map removal should leave table present but empty.
- **Risks**:
  - Ambiguity of intent if table persistence is accidental vs required contract.
  - Same golden brittleness to textual formatting.
- **Study notes**:
  - Compare with create fixture to confirm expected lifecycle is “add map” then “remove map, keep table”.
  - Review related tests for whether full table deletion is tested separately.

