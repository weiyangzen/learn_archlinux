# Research: sources/multimedia/v4l-utils/lib/libv4l-mplane/libv4l-mplane.c

Source group: `group-026284-6db245f68fc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/lib/libv4l-mplane/libv4l-mplane.c`

- **Purpose:** `libv4l` plugin that emulates single-plane V4L2 APIs on devices that only expose multi-plane (`*_MPLANE`) capture/output capabilities.
- **Important symbols/configuration:** `struct mplane_plugin` feature flags; `plugin_init`, `plugin_close`, `plugin_ioctl`, `plugin_read`, `plugin_write`; `querycap_ioctl`, `try_set_fmt_ioctl`, `get_fmt_ioctl`, `create_bufs_ioctl`, `buf_ioctl`; `convert_type`; `sanitize_format`; `SIMPLE_CONVERT_IOCTL` macro; exported entrypoint `libv4l2_plugin` (`libv4l_dev_ops`).
- **Behavior highlights:**  
  - `plugin_init` enables plugin only when classic capture/output caps are missing but mplane caps exist.  
  - `VIDIOC_QUERYCAP` response is rewritten to advertise classic caps and hide mplane caps.  
  - Format ioctls map `v4l2_pix_format` <-> `v4l2_pix_format_mplane` with `num_planes=1`.  
  - Buffer ioctls wrap/unwrap one `v4l2_plane` into legacy `v4l2_buffer`.  
  - Explicitly rejects caller use of `*_MPLANE` buffer types (`EINVAL`) to enforce abstraction boundary.
- **Dependencies:** Linux/OpenBSD V4L2 headers, raw syscalls (`SYS_ioctl/read/write`), `libv4l-plugin.h`, libc (`errno`, `memcpy`, `calloc`, etc.).
- **Integration role:** Loaded as a runtime `libv4l2` plugin; intercepts file descriptor operations through `libv4l_dev_ops` and forwards transformed ioctls to kernel drivers.
- **Risks/limitations:**  
  - Only safe for effectively single-plane formats; `get_fmt_ioctl` fails if `num_planes > 1`.  
  - Capability rewriting may mask true device characteristics from upper layers.  
  - `plugin_ioctl` currently ignores `dev_ops_priv` state, so conversion is global per ioctl call path once plugin is active.  
  - `printf`/`perror` side effects can be noisy in library contexts.
- **Study notes:** Track all ioctl translation paths as a compatibility shim pattern; pay attention to `V4L2_PIX_FMT_PRIV_MAGIC` handling, since extended pixel fields are sanitized explicitly before conversion.

## `sources/multimedia/v4l-utils/lib/libv4l-mplane/meson.build`

- **Purpose:** Meson definition to build/install the `v4l-mplane` plugin module.
- **Important symbols/configuration:** `libv4l_mplane_sources`, `libv4l_mplane_deps`, conditional `-fvisibility=hidden` via `have_visibility`, `shared_module('v4l-mplane', ...)`, `install_dir : libv4l2plugindir`, `dep_libv4l_mplane`.
- **Dependencies:** `dep_threads`, `v4l2_utils_incdir`, Meson variables from parent build (`have_visibility`, `libv4l2plugindir`).
- **Integration role:** Produces a shared module (not a regular shared library) intended for plugin discovery/loading by `libv4l2`.
- **Risks/limitations:** Correct runtime behavior depends on plugin install path and symbol visibility setup; misconfigured `libv4l2plugindir` would silently break plugin loading.
- **Study notes:** Build config mirrors plugin ABI expectations: hidden-by-default symbols plus one exported plugin ops object from C source.

