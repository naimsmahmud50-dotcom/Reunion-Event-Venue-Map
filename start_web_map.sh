#!/usr/bin/env bash
# Start Interactive 3D Venue Map Web Server
PORT=${1:-3000}
echo "=========================================================="
echo " Starting Grand Reunion 3D Interactive Venue Map Server..."
echo " URL: http://localhost:$PORT"
echo "=========================================================="
python3 -m http.server "$PORT" --directory web
