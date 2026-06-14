#!/bin/bash
echo "[*] Setting up Yogendra OS Shield..."
sudo apt update
sudo apt install python3 python3-pip -y
pip3 install psutil requests
echo "[+] Setup Complete. Run with: sudo python3 os_shield.py"