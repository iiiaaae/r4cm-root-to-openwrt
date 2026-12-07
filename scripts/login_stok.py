#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 登录小米路由器 Web API 获取 stok（sha1(nonce + sha1(password+key)) 流程）
# 用法: python3 login_stok.py <ROUTER_IP> <ADMIN_PASSWORD>
import sys, time, re, random, hashlib, requests

IP = sys.argv[1] if len(sys.argv) > 1 else "192.168.31.1"
PASSWORD = sys.argv[2] if len(sys.argv) > 2 else "<ADMIN_PASSWORD>"

s = requests.Session()
page = s.get(f"http://{IP}/cgi-bin/luci/web", timeout=8).text
mac = re.findall(r"deviceId = '(.*?)'", page)[0]
key = re.findall(r"key: '(.*)',", page)[0]
nonce = f"0_{mac}_{int(time.time())}_{random.randint(1000, 10000)}"
account_str = hashlib.sha1((PASSWORD + key).encode()).hexdigest()
pwhash = hashlib.sha1((nonce + account_str).encode()).hexdigest()
r = s.post(f"http://{IP}/cgi-bin/luci/api/xqsystem/login",
           data={"username": "admin", "password": pwhash, "logtype": "2", "nonce": nonce},
           headers={"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
           timeout=8)
print(re.findall(r'"token":"(.*?)"', r.text)[0])
