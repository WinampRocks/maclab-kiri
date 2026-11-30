# Linux guest kernel source

MacLab Kiri is currently source-only. The separate Linux guest kernel is GPL-2.0-only. Its exact build inputs are `kiri.config`, `kiri-x86_64.config`, `maclab.config`, `build.sh` and `patches/`, with the Linux version pinned in the build script.

If a kernel binary is distributed, provide its exact complete corresponding source along with it or through an appropriate source offer. Build the corresponding source archive from the matching revision:

```sh
scripts/ci/kernel-source.sh target/maclab-kiri-kernel-source.tar.xz
```

No kernel binary or download service is provided by this source snapshot.
