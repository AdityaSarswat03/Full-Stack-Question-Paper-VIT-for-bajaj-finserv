#!/usr/bin/env bash
set -euo pipefail

if ! command -v railway >/dev/null 2>&1; then
  echo "Installing Railway CLI via npm..."
  npm i -g @railway/cli
fi

echo "Logging into Railway (browser window may open)..."
railway login

echo "Initializing project..."
railway init --new --name vit-bfhl-fastapi

echo "Linking and deploying..."
railway up
