#!/usr/bin/env python3
"""Create the tested overlay variants of Netlab's published XL fabric."""
from argparse import ArgumentParser
from pathlib import Path
import yaml

parser = ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("count", type=int, choices=(208, 400, 496, 600))
parser.add_argument("output", type=Path)
args = parser.parse_args()
sizes = {208: (64, 64, 64), 400: (128, 128, 128),
         496: (160, 160, 160), 600: (195, 195, 194)}
a = yaml.safe_load(args.source.read_text())
a["defaults.const.MAX_NODE_ID"] = 400 if args.count == 208 else 768 if args.count == 600 else 600
a["evpn.session"] = ["ibgp", "ebgp"]
a["bgp.community.ebgp"] = ["standard", "large", "extended"]
asn = 65100 if args.count == 208 else 64512
for group, count in zip(("LA", "LB", "LC"), sizes[args.count]):
    a["nodes"][group]["clone.count"] = count
    for i in range(1, count + 1):
        if asn == 65000:
            asn += 1
        a["nodes"][f"{group}-{i:02}"] = {"bgp.as": asn}
        asn += 1
for link in a["links"]:
    if "LA.bgp.allowas_in" in link:
        del link["LA.bgp.allowas_in"]
        link["LA"] = None
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(yaml.safe_dump(a, sort_keys=False))
