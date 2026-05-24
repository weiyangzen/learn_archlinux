# Research: sources/base-system/systemd/mkosi/mkosi.extra.common/etc/issue

Source group: `group-008484-92bbd67ec6bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.extra.common/etc/issue`

**Purpose**
- Provides the pre-login console banner (`/etc/issue`) for mkosi-built systemd images.
- Communicates that the image is derived from the systemd source tree.

**Important Symbols / Configuration**
- `\S`: Expands to system/OS identification string at display time.
- `\r`: Expands to kernel release.
- `\m`: Expands to machine hardware name (architecture).
- `\l`: Expands to TTY line/device.
- Static text: `"(built from systemd tree)"` is an explicit provenance marker.

**Dependencies**
- Interpreted by login/getty stack that reads `/etc/issue` (typically via util-linux/systemd getty environment).
- Relies on standard escape-sequence expansion support in issue/banner handling.

**Integration Role**
- Lives under `mkosi.extra.common`, so it likely applies as a shared customization across multiple mkosi image builds in this tree.
- Acts as lightweight runtime metadata for operators during console access.

**Risks / Caveats**
- Banner discloses build origin and runtime details (kernel, arch, tty), which may be undesirable in hardened/public environments.
- If escape expansion behavior differs across login implementations, rendered output may vary.

**Study Notes**
- This file is purely presentation/configuration, not executable logic.
- Useful anchor when tracing mkosi image identity customization and base-image UX defaults.

