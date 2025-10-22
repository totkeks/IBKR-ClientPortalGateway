#!/bin/bash
set -e

(sleep 5 && python3 /app/login.py --headless) &

exec ./run.sh gateway conf.yaml
