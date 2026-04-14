#!/bin/bash
# Deploy treadmill bridge on Brian (Synology NAS or home server)
# Run once after cloning the repo on Brian
# Usage: bash deploy.sh --api-url http://YOUR_API/workouts

set -e

API_URL=""
INSTALL_DIR="$HOME/treadmill-ui"
SERVICE_NAME="treadmill-bridge"

# Parse args
while [[ $# -gt 0 ]]; do
    case $1 in
        --api-url) API_URL="$2"; shift 2 ;;
        *) echo "Unknown arg: $1"; exit 1 ;;
    esac
done

if [[ -z "$API_URL" ]]; then
    echo "Usage: bash deploy.sh --api-url http://YOUR_API/workouts"
    exit 1
fi

echo "==> Setting up Python venv..."
cd "$INSTALL_DIR/bridge"
python3 -m venv venv
venv/bin/pip install --quiet --upgrade pip
venv/bin/pip install --quiet -r requirements.txt

echo "==> Writing systemd service..."
sudo tee /etc/systemd/system/${SERVICE_NAME}.service > /dev/null <<EOF
[Unit]
Description=NordicTrack Treadmill → API Bridge
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$INSTALL_DIR/bridge
ExecStart=$INSTALL_DIR/bridge/venv/bin/python bridge.py \\
    --treadmill-ip 192.168.0.70 \\
    --api-url $API_URL
Restart=on-failure
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

echo "==> Enabling and starting service..."
sudo systemctl daemon-reload
sudo systemctl enable ${SERVICE_NAME}
sudo systemctl start ${SERVICE_NAME}

echo ""
echo "==> Done. Check status with:"
echo "    sudo systemctl status ${SERVICE_NAME}"
echo "    sudo journalctl -u ${SERVICE_NAME} -f"
