#!/bin/bash
sudo apt update -y
sudo apt install -y python3 python3-pip
pip3 install flask
nohup python3 app.py > app.log 2>&1 &
