# MacLab Kiri

MacLab Kiri is a modified version of [Kiri](https://github.com/libracoder/kiri) for running large network labs on a single Apple Silicon Mac.

Instead of one heavy vendor VM per router, each router is a lightweight container, and they all share one small Linux VM.

Tested to 350 CapeOS routers and 600 FRR routers on a Mac Studio (M4 Max, 36 GiB).

This is an unofficial modified version, not affiliated with or endorsed by the Kiri project (Canestack Labs). It is based on [Kiri v0.2.2](https://github.com/libracoder/kiri/tree/686bffa5f38ba6ecc3d086c36ec7148cd7fb976a).

## What the modifications add

- Router-to-router links are direct virtual cables instead of bridges, so a link failure looks like a real one to both ends
- Per-link MTU, including jumbo frames for VXLAN/EVPN underlays
- LLDP passes across lab links
- Kernel support for MPLS, SRv6 and VLAN-aware bridging
- Tuning so hundreds of routers fit in one VM

The full list is in [MODIFICATIONS.md](MODIFICATIONS.md).

## Build

You need an Apple Silicon Mac with Rust, the Xcode command-line tools, and a Docker-compatible engine (used to build the Linux guest).

```sh
rustup target add aarch64-unknown-linux-musl
cargo xtask kernel
cargo xtask disk
cargo xtask guest
cargo xtask host
```

## Run

Run the daemon with its own state directory and socket, so it stays separate from any Docker setup you already have:

```sh
state="$HOME/.maclab-kiri"
mkdir -p "$state/home" "$state/data" "$state/run"
HOME="$state/home" KIRI_DATA_DIR="$state/data" KIRI_SOCKET="$state/run/docker.sock" \
  KIRI_GUEST_DIR="$PWD/guest/out" KIRI_NO_FINDER=1 KIRI_HTTP_PORT=48081 KIRI_HTTPS_PORT=48443 \
  ./target/release/kiri daemon
```

Then, from another terminal:

```sh
docker -H unix://$HOME/.maclab-kiri/run/docker.sock ps
```

## Testing

Tested on a Mac Studio (M4 Max, 36 GiB, 6 vCPUs given to the VM) with real routing daemons forwarding real traffic. These are functional tests, not throughput tests.

| Routers | Protocols | Links | VM memory used | Per router |
|---|---|---:|---:|---:|
| 350 CapeOS (Cisco-style CLI) | OSPFv2, eBGP, LLDP | 350 | 24.5 GiB | about 61 MiB |
| 600 FRR, no CapeOS | OSPFv2, eBGP, EVPN/VXLAN | 2,968 | 24.9 GiB | about 37 MiB |

CapeOS routers run CapeOS 0.11.2 with local performance patches, using the default full profile and configured through the CapeOS CLI. Of the 61 MiB per router, about 21 MiB is CapeOS and 38 MiB is FRR. At 350 routers all 700 OSPF adjacencies and 700 BGP sessions came up, every router learned every remote route, and every router's CLI answered.

The FRR lab is based on [Netlab's extra-large fabric](https://github.com/ipspace/netlab/blob/fa35bd0c90d4348a7d9ce0e104c80a4a33dd472d/tests/platform-integration/large/x-large-fabric.yml), scaled out with more leaf pods. At 600 routers all BGP, EVPN and OSPF sessions came up and all 1,168 sampled paths forwarded traffic.

## Limits

- This repo is the container engine only. The Containerlab integration and CapeOS image used for testing are not included.
- Only the headless lab setup on Apple Silicon is tested.
- Don't use upstream Kiri's updater with MacLab Kiri.
- No router images are included. Juniper cRPD works on ARM64 if you bring your own licensed image.
- LLDP and LACP are sometimes slow to come up at startup.
- CapeOS at scale is tested with the Cisco-style CLI and OSPFv2/BGP only. The Arista-style CLI and EVPN have been tested in small labs, not at scale.
- At 350 CapeOS routers the idle VM uses most of its 6 CPU cores.

## License

Apache-2.0, the same as upstream. The upstream [LICENSE](LICENSE) and [NOTICE](NOTICE) are unchanged. The Linux guest kernel is GPL-2.0; see [guest/kernel/SOURCE_OFFER.md](guest/kernel/SOURCE_OFFER.md).
