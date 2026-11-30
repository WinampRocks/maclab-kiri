#!/bin/sh
set -eu
: "${FRR_DAEMONS:?Missing Netlab daemon selection}"
: "${FRR_EXPECT_PORTS:?Missing expected interface count}"
mkdir -p /run/frr /run/netlab-fabric
chown frr:frr /run/frr
# Use the official package's options and only enable Netlab's selected daemons.
for d in $FRR_DAEMONS; do
  case "$d" in
    zebra|staticd|mgmtd|watchfrr) : ;;
    bgpd|ospfd|ospf6d|isisd|ldpd|pathd|bfdd)
      test -x "/usr/lib/frr/$d"
      sed -i "s/^$d=no/$d=yes/" /etc/frr/daemons
      grep -qx "$d=yes" /etc/frr/daemons ;;
    *) echo "Unrecognized daemon $d" >&2; exit 2 ;;
  esac
done
# The Kiri runtime attaches stopped nodes' links in the original port order.
i=0
until [ "$i" -ge 180 ]; do
  n=1
  while [ "$n" -le "$FRR_EXPECT_PORTS" ] && [ -e "/sys/class/net/eth$n" ]; do n=$((n+1)); done
  [ "$n" -gt "$FRR_EXPECT_PORTS" ] && break
  i=$((i+1)); sleep 1
done
[ "$n" -gt "$FRR_EXPECT_PORTS" ] || { echo "Missing expected eth$n" >&2; exit 3; }
# Standard FRR init and original Netlab-generated scripts, not a new NOS.
/usr/lib/frr/frrinit.sh start
sleep 1
/bin/sh /flash/startup-config
touch /run/netlab-fabric/ready
exec sleep infinity
