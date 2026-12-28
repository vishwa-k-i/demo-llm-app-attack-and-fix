#!/usr/bin/env bash
nohup ollama serve > /tmp/ollama.log 2>&1 &
sleep 3
ollama list | grep -q "llama3.2:1b" || ollama pull llama3.2:1b