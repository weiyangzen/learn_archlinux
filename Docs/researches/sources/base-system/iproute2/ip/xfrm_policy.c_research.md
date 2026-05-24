# Research: sources/base-system/iproute2/ip/xfrm_policy.c

Source group: `group-003340-3f843a00ae48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/ip/xfrm_policy.c`

- **Purpose**
  - Implements `ip xfrm policy ...` CLI subcommands for Security Policy Database (SPD): add/update/delete/get/list/deleteall/flush/count/set/setdefault/getdefault.
  - Builds and parses Netlink XFRM policy messages (`XFRM_MSG_*POLICY`, SPD info/default-policy messages).

- **Important symbols/configuration**
  - Entry point: `do_xfrm_policy()`.
  - Core request builders:
    - `xfrm_policy_modify()` for add/update.
    - `xfrm_policy_get_or_delete()` for get/delete.
    - `xfrm_policy_list_or_deleteall()` for list/deleteall loop.
    - `xfrm_policy_flush()`, `xfrm_spd_setinfo()`, `xfrm_spd_getinfo()`, `xfrm_spd_setdefault()`, `xfrm_spd_getdefault()`.
  - Parsing helpers: `xfrm_policy_dir_parse`, `xfrm_policy_ptype_parse`, `xfrm_policy_flag_parse`, `xfrm_tmpl_parse`, `xfrm_sctx_parse`.
  - Print/filter path:
    - `xfrm_policy_print()`, `xfrm_policy_filter_match()`, `print_spdinfo()`, `xfrm_policy_default_print()`.
  - Buffer sizing/macros: `NLMSG_DELETEALL_BUF_SIZE`, `NLMSG_BUF_SIZE`, `RTA_BUF_SIZE`, `XFRM_TMPLS_BUF_SIZE`, `CTX_BUF_SIZE`.

- **Dependencies**
  - Internal helpers from `utils.h`, `xfrm.h`, `ip_common.h` (`rtnl_*`, `addattr_*`, `xfrm_*_parse`, global `filter`, `preferred_family`, `oneline`, `show_stats`).
  - Kernel/userspace ABI structs and attrs (`linux/netlink.h`, `xfrm_userpolicy_info`, `XFRMA_*`, `XFRM_MSG_*`).

- **Integration role**
  - Acts as the SPD-facing CLI adapter: translates user tokens to strict XFRM netlink attrs and translates kernel replies/events to human-readable output.
  - Shares parsing/filtering conventions with `xfrm_state.c`, enabling consistent `ip xfrm` UX.

- **Risks / edge cases**
  - Heavy `exit()` usage in helpers: library-style reuse is hard; any parse error is process-fatal.
  - Fixed local buffers for templates/context/deleteall batching; guarded, but truncation/early-stop behavior depends on buffer capacity.
  - Default family fallback to IPv4 (`AF_INET`) when unspecified may surprise users expecting dual-stack behavior.
  - Mark handling differs by operation (`mark.m` vs `mark.m & mark.v` checks), easy to misuse if caller assumes uniform semantics.
  - Delete-all is iterative dump+delete; concurrent policy churn may require multiple rounds (handled by loop, but timing-sensitive).

- **Study notes**
  - Trace one full flow: `add` with `tmpl/mark/if_id/offload` to understand attr packing order.
  - Compare filter semantics in `xfrm_policy_filter_match()` (mask/xor rules) with state filtering for consistency.
  - Review how `XFRMA_POLICY_TYPE`, `XFRMA_SEC_CTX`, `XFRMA_IF_ID`, `XFRMA_OFFLOAD_DEV` are conditionally attached.

---

## `sources/base-system/iproute2/ip/xfrm_state.c`

- **Purpose**
  - Implements `ip xfrm state ...` CLI subcommands for Security Association Database (SAD): add/update/allocspi/delete/get/list/deleteall/flush/count.
  - Encodes SA-specific options (algorithms, replay/ESN, encapsulation, offload, marks, COA, extra flags) into netlink XFRM state messages.

- **Important symbols/configuration**
  - Entry point: `do_xfrm_state()`.
  - Core request builders:
    - `xfrm_state_modify()` for add/update (largest logic surface).
    - `xfrm_state_allocspi()` for SPI allocation.
    - `xfrm_state_get_or_delete()`, `xfrm_state_list_or_deleteall()`, `xfrm_state_flush()`, `xfrm_sad_getinfo()`.
  - Parsing helpers:
    - `xfrm_algo_parse()`, `xfrm_seq_parse()`, `xfrm_state_flag_parse()`, `xfrm_state_extra_flag_parse()`, `xfrm_dir_parse()`.
  - Print/filter path:
    - `xfrm_state_filter_match()`, `__do_xfrm_state_print()`, `xfrm_state_print()`, `xfrm_state_print_nokeys()`, `print_sadinfo()`.
  - Key validations:
    - Protocol/mode/algo compatibility checks (ESP/AH/COMP/RO).
    - ESN + replay-window constraints (`XFRMA_REPLAY_ESN_MAX`, direction-dependent check).

- **Dependencies**
  - Same shared infra as policy file (`rtnl_*`, `addattr_*`, parsing utilities, globals from `xfrm.h`/`ip_common.h`).
  - XFRM userspace ABI SA structs/attrs (`xfrm_usersa_info`, `xfrm_userspi_info`, `XFRMA_*`, `XFRM_MSG_*`).

- **Integration role**
  - SA-side counterpart to policy handling; this is the primary userspace constructor for kernel SA objects.
  - Feeds printable SA events and dump output into shared formatting functions (`xfrm_state_info_print`).

- **Risks / edge cases**
  - Complex argument state machine in `xfrm_state_modify()` increases regression risk when adding new keywords.
  - Algorithm key parsing supports raw or `0x` hex; malformed/oversized key material is fatal.
  - Replay/ESN branch selection is subtle (standard replay attr vs ESN attr); wrong combinations fail late.
  - Offload parsing preserves backward compatibility (implicit crypto mode), which can hide user mistakes.
  - Delete-all batching uses fixed buffer and skips certain proto types (`IPIP`, `IPV6`) in keep callback; behavior is intentional but non-obvious.

- **Study notes**
  - Start with `xfrm_state_modify()` and map CLI tokens to attrs; it is the canonical SA encoder.
  - Focus on protocol-specific validation blocks to understand supported combinations and error paths.
  - Compare list filtering (`XFRMA_ADDRESS_FILTER`, proto attr) with post-receive `xfrm_state_filter_match()` to see kernel-side vs user-side filtering split.

