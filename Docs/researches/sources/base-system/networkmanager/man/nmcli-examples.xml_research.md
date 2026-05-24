# Research: sources/base-system/networkmanager/man/nmcli-examples.xml

Source group: `group-003915-8d7230755bf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/man/nmcli-examples.xml`

- **Purpose**
  - DocBook manpage source for `nmcli-examples(7)`: runnable scenario-based examples for common and advanced `nmcli` operations (Wi-Fi, VPN, bonding/team/bridge, SR-IOV, offline keyfile editing, checkpoints, dispatcher scripts, interactive editor sessions).

- **Important symbols / configuration**
  - Uses DocBook `refentry` structure and shared entity file `common.ent`; version is injected via `&NM_VERSION;`.
  - High-signal options demonstrated: `--ask`, `--fields/-f`, `--get-values/-g`, `--offline`, `--terse/-t`, `--escape`, `--mode`, `--pretty`, device checkpoint workflow, and controller/port model (`controller` field).
  - Cross-links to `nmcli(1)`, `NetworkManager.conf(5)`, `nm-settings-nmcli(5)`, `NetworkManager(8)`.

- **Dependencies**
  - Runtime dependencies implied by examples: NetworkManager daemon, PolicyKit (`pkaction`/policy file), VPN plugins, `teamd` for team, `dnsmasq` for shared modes, dispatcher script support under `/etc/NetworkManager/dispatcher.d/`.

- **Integration role**
  - Companion to `nmcli(1)`: translates command reference into operational workflows and safe remote-change patterns (checkpoint/rollback).
  - Serves as scripting/operator guidance for installer/provisioning contexts via `--offline` keyfile generation.

- **Risks / quality notes**
  - Example drift risk: commands can age across NM releases (deprecated terms like “slave” discussed indirectly elsewhere).
  - Contains minor textual inconsistencies/typos (`NetworkManger`, `unintentionaly`) and at least one command/description mismatch in SR-IOV example (`ifname em1` command vs prose mentioning `ens4` PF).
  - Embedded shell example uses simple `grep` parsing of localized output; fragile unless locale forced (`LC_ALL=C` is set in sample, which helps).

- **Study notes**
  - Treat this file as the practical cookbook; pair each example with the formal option semantics in `nmcli.xml`.
  - Particularly useful sections for automation safety: `--offline` and `device checkpoint` examples.

---

### FILE: `sources/base-system/networkmanager/man/nmcli.xml`

- **Purpose**
  - Primary DocBook source for `nmcli(1)`: full CLI contract (global options, command groups, command syntax, environment behavior, exit codes, and baseline examples).

- **Important symbols / configuration**
  - Top-level command groups documented: `general`, `networking`, `radio`, `connection`, `device`, `agent`, `monitor`.
  - Key global behavior flags: `--ask`, `--colors`, `--escape`, `--fields`, `--get-values`, `--mode`, `--pretty`, `--terse`, `--offline`, `--wait`, `--complete-args`.
  - Explicit environment controls for scripting and UX: `LC_ALL`, `LC_MESSAGES`, `LANG`, `NO_COLOR`, `PAGER`, `TERM`.
  - Exit status map is defined (notably `3` timeout, `8` NM not running, `10` object not found, `65` completion expects filename).
  - References `nm-settings-nmcli(5)` for property namespace and `nm-settings-keyfile(5)` for offline keyfile format.

- **Dependencies**
  - Strong coupling to NetworkManager D-Bus model (IDs by `id/uuid/path/apath`), PolicyKit authorization, VPN plugins for import/export, terminal-colors/pager tooling for presentation behavior.
  - Mentions external settings plugins (`keyfile`, `ifcfg-rh`) for migration.

- **Integration role**
  - Authoritative interface spec that other docs (`nmcli-examples(7)`, `nmtui(1)`) and scripts should align with.
  - Defines machine-parseable usage patterns (`--terse`, `--get-values`, locale notes) and safe operational behaviors (`device checkpoint`, timeout semantics).

- **Risks / quality notes**
  - Script fragility if relying on abbreviations: file explicitly warns uniqueness can break as options evolve.
  - Localization can break parsers unless locale is pinned (`LC_ALL=C` guidance included).
  - Potential maintenance noise: very large command surface plus long in-file command-type list increases drift risk.
  - Minor doc hygiene oddities visible (e.g., duplicated nested `<link>` wrappers in a couple places), likely harmless but worth linting.

- **Study notes**
  - For automation, prioritize: `--get-values`, `--terse`, explicit `--fields`, explicit `--wait`, and locale pinning.
  - For profile lifecycle understanding, focus on `connection` vs `device` command semantics (especially `down` behavior differences and autoconnect blocking).

---

### FILE: `sources/base-system/networkmanager/man/nmtui.xml`

- **Purpose**
  - DocBook source for `nmtui(1)`: curses-based TUI frontend to NetworkManager for interactive users.

- **Important symbols / configuration**
  - Three activities documented: `edit`, `connect`, `hostname`.
  - Alternate entrypoint binaries (`nmtui-edit`, `nmtui-connect`, `nmtui-hostname`) map directly to those activities.
  - Uses the same DocBook/entity pattern (`common.ent`, `&NM_VERSION;`) as other man sources.

- **Dependencies**
  - Depends on NetworkManager runtime; references ecosystem tools `nmcli`, `nm-applet`, and `nm-connection-editor` for equivalent functionality comparisons.

- **Integration role**
  - Provides a terminal-native UX layer complementary to `nmcli` (scriptable CLI) and GUI applets/editors.
  - Useful for headless or low-GUI environments where interactive form-based editing is preferred over raw CLI commands.

- **Risks / quality notes**
  - Minimal manpage: intentionally concise, but limited operational detail compared with `nmcli(1)`; users may still need `nmcli` docs for advanced/automated workflows.
  - Terminology and feature parity claims (“similar functionality”) may lag if related tools evolve.

- **Study notes**
  - Treat as an entrypoint/orientation doc; use it with `nmcli(1)` for full capability coverage and scripting behavior.

