# Lab reproduction

Patches and topology generators used to test MacLab Kiri. FRR is unmodified. Results are in the [main README](../README.md).

## Containerlab

Apply `containerlab/runtime.patch` to [Containerlab](https://github.com/srl-labs/containerlab/tree/c83b138f8b7174ad1b9ce45b3ad7d6624ab19e27) at `c83b138`. With Go 1.26 or compatible:

```sh
CGO_ENABLED=0 GOOS=darwin GOARCH=arm64 go build -o containerlab ./cmd/kiri-native
KIRI_SOCKET=/path/to/kiri/run/docker.sock ./containerlab deploy -t /path/to/lab.clab.yml --max-workers 15 --timeout 15m
```

Optional TopoViewer patches: `containerlab/gui-lifecycle.patch` for Containerlab and `containerlab/api-server.patch` for [clab-api-server v0.10.1](https://github.com/srl-labs/clab-api-server/tree/4c316f8316c90a28879619d75390137fe121286d), with sibling checkouts named `containerlab` and `clab-api-server`.

## CapeOS

Apply `capeos/optimizations.patch` to [CapeOS 0.11.2](https://gitlab.com/networkdoodles/capeos/-/tree/a61c43c02eebefdaf0dec82ad8e41a44d4a16e37) at `a61c43c`. The default full profile is unchanged. Build from the patched checkout:

```sh
docker build --platform linux/arm64 -f /path/to/lab-reproduction/capeos/Dockerfile -t capeos-bolt:patched .
```

## Topologies

From `topologies/`, with Python 3 and PyYAML:

**CapeOS ring**

```sh
python3 bolt-ring.py 350 --output bolt-350
```

**FRR fabric** — based on [Netlab's XL fabric](https://github.com/ipspace/netlab/blob/fa35bd0c90d4348a7d9ce0e104c80a4a33dd472d/tests/platform-integration/large/x-large-fabric.yml).

```sh
docker build --platform linux/arm64 -f Dockerfile.frr -t frr:10.7.1-netlab .
python3 netlab-xl.py /path/to/netlab/tests/platform-integration/large/x-large-fabric.yml 600 render/topology.yml
(cd render && netlab create)
python3 adapt-netlab.py render fabric-600
```

Use the linked Netlab revision. Import both ARM64 images into Kiri and deploy the generated `lab.clab.yml`.
