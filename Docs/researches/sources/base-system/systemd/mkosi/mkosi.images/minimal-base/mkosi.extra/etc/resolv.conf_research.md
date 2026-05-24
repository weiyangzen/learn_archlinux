# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.extra/etc/resolv.conf

Source group: `group-008526-87a8af15b162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.extra/etc/resolv.conf`

- **Purpose**
  - Provides a placeholder (`stub`) `resolv.conf` inside the mkosi minimal-base image.
  - Intended to be used as a mount target for the host system’s real `resolv.conf`, rather than carrying static DNS settings in-image.

- **Important Symbols / Configuration**
  - `# SPDX-License-Identifier: LGPL-2.1-or-later`: license metadata header.
  - No active resolver directives (`nameserver`, `search`, `options`) are present by design.

- **Dependencies**
  - Relies on external runtime setup (mount/bind mechanism from host or build/runtime tooling) to supply actual DNS resolver content.
  - Implicit dependency on whatever process orchestrates mkosi image boot/runtime networking behavior.

- **Integration Role**
  - Fits into `mkosi.extra/etc/` as image overlay content for minimal-base.
  - Supports systemd/mkosi workflows where `/etc/resolv.conf` is managed dynamically from outside the image.

- **Risks / Caveats**
  - If host resolver file is not mounted or injected, DNS resolution may fail in the image/container environment.
  - Debugging networking issues can be confusing because the file itself is intentionally non-functional without external wiring.

- **Study Notes**
  - Treat this file as infrastructure glue, not DNS config.
  - To validate behavior, inspect runtime mount setup and confirm `/etc/resolv.conf` inside the running instance resolves to host-provided content.

