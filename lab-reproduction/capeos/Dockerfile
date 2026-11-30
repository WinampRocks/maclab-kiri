FROM ghcr.io/dkhenderson2/capeos-bolt:0.11.2
COPY image/entrypoint.sh /usr/local/sbin/capeos-entrypoint
COPY src/capeos/daemon.py src/capeos/events.py src/capeos/live.py /opt/capeos/lib/python3.11/site-packages/capeos/
COPY src/capeos/cli/session.py /opt/capeos/lib/python3.11/site-packages/capeos/cli/
COPY src/capeos/dialects/bolt/__init__.py src/capeos/dialects/bolt/commands.py src/capeos/dialects/bolt/ipv6.py /opt/capeos/lib/python3.11/site-packages/capeos/dialects/bolt/
COPY src/capeos/backend/frr_profile.py src/capeos/backend/frr_event_socket.py /opt/capeos/lib/python3.11/site-packages/capeos/backend/
