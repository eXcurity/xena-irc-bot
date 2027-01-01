#!/bin/sh
# Installs Xena as a 24/7 service on a Debian/Ubuntu server.
# Run as root from the folder that holds xena.py, .env, memory.json, logs/ and deploy/:
#   sudo sh deploy/setup.sh
set -e
cd "$(dirname "$0")/.."

[ -f xena.py ] && [ -f .env ] || { echo "xena.py e .env têm de estar nesta pasta"; exit 1; }

apt-get update -qq
apt-get install -y -qq python3 ca-certificates tzdata
timedatectl set-timezone Europe/Lisbon 2>/dev/null || true

id xena >/dev/null 2>&1 || useradd --system --home /opt/xena --shell /usr/sbin/nologin xena
mkdir -p /opt/xena/logs
cp xena.py .env /opt/xena/
[ -f memory.json ] && cp memory.json /opt/xena/
[ -d logs ] && cp -r logs/. /opt/xena/logs/ 2>/dev/null || true
chown -R xena:xena /opt/xena
chmod 600 /opt/xena/.env

cp deploy/xena.service /etc/systemd/system/xena.service
systemctl daemon-reload
systemctl enable --now xena
sleep 8
systemctl --no-pager status xena | head -n 5
echo
echo "Feito. Ver o que ela faz:  journalctl -u xena -f"
