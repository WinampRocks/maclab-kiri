#!/bin/sh
# FRR nodes retain read-only /proc/sys. If an explicit, namespaced runtime
# setting already exactly matches the upstream Netlab command, verify it.
# Otherwise delegate unchanged, including any permission failure.
case "${1-}" in
 -w|-qw|-wq)
   if [ "$#" -eq 2 ]; then
     case "$2" in
       *=*)
         key=${2%%=*}; wanted=${2#*=}
         if current=$(/sbin/sysctl -n "$key" 2>/dev/null) && [ "$current" = "$wanted" ]; then
           [ "$1" != "-w" ] || printf '%s = %s (runtime verified)\n' "$key" "$current"
           exit 0
         fi ;;
     esac
   fi ;;
esac
exec /sbin/sysctl "$@"
