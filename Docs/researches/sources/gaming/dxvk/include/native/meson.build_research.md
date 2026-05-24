# Research: sources/gaming/dxvk/include/native/meson.build

Source group: `group-017790-a9826a22c42c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/include/native/meson.build`

### Purpose
Defines how DXVK native-facing headers are installed during Meson build/install, organizing include layout under `.../include/dxvk`.

### Important symbols / configuration
- `install_subdir('directx', ...)`
  - Installs the `directx` include subtree into `get_option('includedir') / 'dxvk'`.
  - `strip_directory: true` flattens away the top `directx` folder level at install target.
  - `exclude_files: '.git'` prevents accidental VCS metadata install.
- `install_subdir('windows', ...)`
  - Same pattern for `windows` headers, also with `strip_directory: true`.
- `install_headers(..., subdir: 'dxvk/wsi')`
  - Explicitly installs WSI bridge headers:
    - `wsi/native_wsi.h`
    - `wsi/native_sdl3.h`
    - `wsi/native_sdl2.h`
    - `wsi/native_glfw.h`

### Dependencies
- Meson built-ins: `install_subdir`, `install_headers`, `get_option('includedir')`.
- File-system dependency on local folders/files: `directx/`, `windows/`, and listed `wsi/*.h`.

### Integration role
- Controls public/native header export surface for downstream consumers and packagers.
- Ensures SDL2/SDL3/GLFW/native WSI integration headers are available in a predictable include path (`dxvk/wsi`).
- Helps keep DXVK include packaging consistent across distros/build environments.

### Risks
- `strip_directory: true` can cause header path collisions if same filenames exist across subtrees.
- If new WSI headers are added but not listed in `install_headers`, installs become incomplete.
- Reliance on manual lists increases maintenance burden vs wildcard-free explicitness tradeoff.
- Excluding only `.git` may miss other unwanted metadata if present.

### Study notes
- Verify installed tree shape with `meson install --destdir ...` to confirm include paths expected by consumers.
- Check whether downstream code includes via `<dxvk/...>` or `<...>` to validate stripping behavior.
- Compare with non-native/include Meson files to see how this native API surface differs from core DXVK headers.

