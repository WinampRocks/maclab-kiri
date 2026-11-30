#!/usr/bin/env python3
"""Translate Netlab's generated host wiring to the isolated Kiri runtime.
No FRR/protocol commands are changed: bundle the original generated files
byte-for-byte so the native backend can mount a single startup file.
"""
from argparse import ArgumentParser
from pathlib import Path
import yaml, base64, hashlib, re

parser = ArgumentParser()
parser.add_argument("source", type=Path, help="Netlab output directory")
parser.add_argument("output", type=Path)
parser.add_argument("--image", default="frr:10.7.1-netlab")
parser.add_argument("--name", default="netlab-fabric")
args = parser.parse_args()
source = args.source.resolve()
a=yaml.safe_load((source/'clab.yml').read_text())
t=a['topology']
nodes=t['nodes']
links=t['links']
dest=args.output
dest.mkdir(parents=True,exist_ok=False)
(dest/'startup').mkdir(exist_ok=True)
count={n:[] for n in nodes}
for l in links:
    if l.get('type')=='dummy':
        e=l['endpoint']
        count[e['node']].append(int(e['interface'][3:]))
    else:
        assert l.get('type','veth')=='veth'
        for e in l['endpoints']:
            n,iface=e.split(':')
            count[n].append(int(iface[3:]))
out={'name':args.name,'mgmt':{'network':f'{args.name}-mgmt','ipv4-subnet':a['mgmt']['ipv4-subnet']},'topology':{'defaults':{'kind':'linux','image':args.image,'cap-add':['NET_ADMIN','NET_RAW','SYS_ADMIN'],'sysctls':{'net.ipv4.ip_forward':'1','net.ipv6.conf.all.forwarding':'0','net.ipv4.conf.all.arp_announce':'2','net.ipv4.fib_multipath_hash_policy':'1','net.ipv6.conf.default.disable_ipv6':'1'}},'nodes':{},'links':links}}
for name, n in nodes.items():
    assert sorted(count[name])==list(range(1,len(count[name])+1)),(name,count[name])
    assert n['kind']=='frr' and n.get('exec')==['sleep 1']
    # Kiri maintains management /etc/hosts; the Netlab routing files use numeric addresses.
    stack=['#!/bin/sh','set -eu','mkdir -p /run/netlab-fabric']
    for bind in n['binds']:
        path,target,*other=bind.split(':')
        if target=='/etc/hosts':continue
        assert target.startswith('/etc/config/') and re.fullmatch(r'[A-Za-z0-9@._-]+',target.rsplit('/',1)[1]),target
        file=(source/path).resolve()
        assert file.is_relative_to(source.resolve()) and file.is_file()
        raw=file.read_bytes()
        sha=hashlib.sha256(raw).hexdigest()
        filename='/run/netlab-fabric/'+target.rsplit('/',1)[1]
        payload=base64.b64encode(raw).decode('ascii')
        stack.extend([f"printf '%s' '{payload}' | base64 -d > '{filename}'", f"printf '%s  %s\\n' '{sha}' '{filename}' | sha256sum -c -",f"chmod 700 '{filename}'",f"'{filename}'"])
    destfile=dest/'startup'/f'{name}.sh'
    destfile.write_text('\n'.join(stack)+'\n')
    out['topology']['nodes'][name]={'mgmt-ipv4':n['mgmt-ipv4'],'startup-config':f'startup/{name}.sh','env':{'FRR_DAEMONS':' '.join(n['daemons']),'FRR_EXPECT_PORTS':str(len(count[name]))},'labels':{'netlab-group':n['group']}}
(dest/'lab.clab.yml').write_text(yaml.safe_dump(out,sort_keys=False))
