#!/usr/bin/env python3
from argparse import ArgumentParser
from pathlib import Path

parser = ArgumentParser(description="Generate a CapeOS Bolt routing ring.")
parser.add_argument("count", type=int)
parser.add_argument("--profile", choices=("full", "ospfv2-bgp", "ospfv2"), default="full")
parser.add_argument("--image", default="capeos-bolt:patched")
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
count, profile = args.count, args.profile
if not 3 <= count <= 768:
    parser.error("count must be between 3 and 768")
scenario = f"{count}-{profile}"
folder = args.output
cfg = folder / "configs"
cfg.mkdir(parents=True, exist_ok=False)
name=f'bolt-ring-{scenario}';lines=[f'name: {name}','topology:','  defaults:','    kind: linux',f'    image: {args.image}','    env:','      CAPEOS_DIALECT: bolt',f'      CAPEOS_FRR_PROFILE: {profile}','  nodes:']
def n(i):return f'r{i:03d}'
def loop(i,q):return f'10.{q}.{(i-1)//254}.{(i-1)%254+1}'
def link(i):return f'10.{100+(i-1)//256}.{(i-1)%256}'
def asn(i):return 64512+i
for i in range(1,count+1):
 prev=(i-2)%count+1;following=i%count+1
 lines += [f'    {n(i)}:',f'      binds: [configs/{n(i)}.cfg:/flash/startup-config]']
 text=f'''hostname {n(i)}
lldp timer 5
lldp holdtime 20
lldp run
!
interface Loopback0
 ip address {loop(i,255)} 255.255.255.255
!
'''
 if profile!='ospfv2':text+=f'''interface Loopback1
 ip address {loop(i,254)} 255.255.255.255
!
'''
 text+=f'''interface GigabitEthernet1
 ip address {link(prev)}.2 255.255.255.0
 ip ospf network point-to-point
 no shutdown
!
interface GigabitEthernet2
 ip address {link(i)}.1 255.255.255.0
 ip ospf network point-to-point
 no shutdown
!
router ospf 1
 router-id {loop(i,255)}
 network {loop(i,255)} 0.0.0.0 area 0
 network {link(prev)}.0 0.0.0.255 area 0
 network {link(i)}.0 0.0.0.255 area 0
!
'''
 if profile!='ospfv2':text+=f'''router bgp {asn(i)}
 bgp router-id {loop(i,255)}
 neighbor {link(prev)}.1 remote-as {asn(prev)}
 neighbor {link(i)}.2 remote-as {asn(following)}
 address-family ipv4
  network {loop(i,254)} mask 255.255.255.255
  neighbor {link(prev)}.1 activate
  neighbor {link(i)}.2 activate
 exit-address-family
!
'''
 (cfg/f'{n(i)}.cfg').write_text(text+'end\n')
lines+=['  links:']+[f'    - endpoints: ["{n(i)}:eth2", "{n(i%count+1)}:eth1"]' for i in range(1,count+1)]
lines+=['mgmt:',f'  network: {name}-mgmt','  ipv4-subnet: 172.30.0.0/22']
(folder/'lab.clab.yml').write_text('\n'.join(lines)+'\n')
