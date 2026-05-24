### `sources/base-system/networkmanager/po/pa.po` (chunk 2/2)

- **Purpose**
  - Punjabi (`pa`) gettext catalog for NetworkManager user-facing text.
  - This chunk mostly covers:
    - `libnmc-setting` property documentation strings (`settings-docs.h.in` references).
    - `nmcli` CLI help/usage, runtime errors, prompts, and status messages.
    - `nmtui` TUI labels, dialogs, and workflow text.

- **Important symbols / configuration patterns**
  - Standard PO primitives: `msgid`, `msgstr`, source refs `#:`, `msgctxt`, `msgid_plural`.
  - Many entries are untranslated (`msgstr ""`) in this chunk, so runtime likely falls back to source English.
  - `#, fuzzy` markers indicate potentially stale/uncertain translations needing review.
  - Format placeholders (`%s`, `%d`, `%u`, `%lld`, `%zd`) and newline/spacing in usage blocks are critical for correctness.
  - Large settings-doc blocks document many NM properties (DNS, routing, DHCP, WireGuard, Wi-Fi security, tunnels, SR-IOV, OVS, team/bond/bridge, etc.).

- **Dependencies**
  - Consumed by gettext/libintl at runtime.
  - String sources come from many C modules (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`).
  - Behavior depends on locale selection and plural-form handling in the PO header (not visible in this chunk).

- **Integration role**
  - Central localization layer for operator UX in both CLI (`nmcli`) and TUI (`nmtui`).
  - Also localizes detailed property descriptions shown in editors/help flows, affecting admin comprehension and safe configuration.

- **Risks**
  - Placeholder mismatch can cause broken output or runtime formatting issues.
  - `fuzzy`/empty translations may produce mixed-language UX and misunderstandings.
  - Highly technical/security-sensitive text (routing, DHCP, VPN/Wi-Fi auth) can be mistranslated and lead to misconfiguration.
  - Long help/usage text is prone to drift when command syntax changes upstream.
  - Existing source typos reflected in strings (e.g., “writting”, “exernal-ids”) complicate translation consistency.

- **Study notes**
  - Prioritize QA on:
    - All `%`-formatted messages.
    - `msgid_plural` pairs.
    - `nmcli connection/device/general` usage blocks.
    - Security and networking-setting descriptions with operational impact.
  - For this file, cross-check fuzzy entries against current `POT` and verify terminology consistency for VPN/Wi-Fi/routing terms.
