#!/bin/bash

echo "[*] INITIATING SOVEREIGNTY PROTOCOL..."

# 1. INSTALL KERNEL & HARDWARE TOOLS
sudo apt-get update
sudo apt-get install -y \
    bpfcc-tools linux-headers-$(uname -r) clang llvm \
    swtpm tpm2-tools tpm2-abrmd

# 2. INSTALL CORE RUNTIME
sudo apt-get install -y python3-pip python3-tk python3-dev build-essential
pip3 install playwright bcc
playwright install-deps

# 3. CREATE DIRECTORY STRUCTURE
mkdir -p profiles modules network genesis bin
chmod +x *.py

echo "[SUCCESS] SYSTEM READY. Run 'sudo python3 lucid_launcher.py'"
