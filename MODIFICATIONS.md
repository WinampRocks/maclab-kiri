# Modifications

Based on Kiri v0.2.2, commit `686bffa5f38ba6ecc3d086c36ec7148cd7fb976a`. Upstream LICENSE and NOTICE are unchanged. The following files are modified or added in this snapshot:

| File | Change |
|---|---|
| `MODIFICATIONS.md` | Modification and upstream-base notice. |
| `README.md` | Purpose of this modified version, build, run and test results. |
| `brand/icon/kiri-app-icon-windows.svg` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/kiri-app-icon.svg` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-1024.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-128.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-16.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-256.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-32.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-512.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-app-icon-64.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/png/kiri-menubar-template@2x.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-16.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-20.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-24.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-256.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-32.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-40.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-48.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri-64.png` | Neutral replacement for an upstream-branded source build asset. |
| `brand/icon/windows/kiri.ico` | Neutral replacement for an upstream-branded source build asset. |
| `brand/installer/windows/wix-banner.bmp` | Neutral replacement for an upstream-branded source build asset. |
| `brand/installer/windows/wix-dialog.bmp` | Neutral replacement for an upstream-branded source build asset. |
| `crates/kiri-image/src/archive.rs` | Stream gzip Docker archives through the existing decoder. |
| `crates/kiri-init/src/linux/agent.rs` | Handle lab network attachment and peer lifecycle. |
| `crates/kiri-init/src/linux/mod.rs` | Boot the isolated VM with a guest agent open-file limit of at least 16,384 and larger IPv4/IPv6 neighbor tables. |
| `crates/kiri-init/src/linux/net.rs` | Addressless L2 bridges, LLDP, MTU and direct-veth attachment. |
| `crates/kiri-init/src/linux/netlink.rs` | Netlink support for peer lifecycle and attachment; receive buffer sized for large acknowledgement batches. |
| `crates/kiri-proto/src/lib.rs` | Carry lab attachment options between host and guest. |
| `crates/kiri/src/daemon/api.rs` | Parse lab network options and direct-link settings. |
| `crates/kiri/src/daemon/engine.rs` | Direct-link lifecycle and per-container health-monitor scoping. |
| `crates/kiri/src/daemon/network.rs` | Addressless networks, MTU, direct-link IPAM identities, opt-in small identity blocks for addressless segments, and reserved host range. |
| `crates/kiri/src/guest.rs` | Set guest-only THP madvise policy. |
| `guest/kernel/SOURCE_OFFER.md` | Kernel source notice for this modified version. |
| `guest/kernel/build.sh` | Apply separate lab kernel configuration. |
| `guest/kernel/maclab.config` | Add VLAN filtering, MPLS, ethtool netlink, IPv4 multipath and SRv6. |
| `scripts/ci/kernel-source.sh` | Include the lab config in the corresponding kernel source archive. |

Snapshot omits upstream promotional logos/generators, release/news docs, benchmark-only and CI workflow files, policy files specific to upstream, and tracked Python bytecode. Source, build configuration, third-party notices and upstream test sources are retained.
