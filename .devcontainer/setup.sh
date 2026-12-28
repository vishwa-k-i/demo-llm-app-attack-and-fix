#!/usr/bin/env bash
set -e
sudo apt-get update && sudo apt-get install -y zstd git-lfs
curl -fsSL https://ollama.com/install.sh | sh
rm -rf .venv
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
echo "source $PWD/.venv/bin/activate" >> ~/.bashrc