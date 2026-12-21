# lab.py - DNS + HTTP + ARP - Ella ondu file alli

import socket
import urllib.request
import subprocess

print("========== 1. DNS ENUMERATION ==========")
website = "google.com"

try:
    ip = socket.gethostbyname(website)
    print(f"{website} -> {ip}")
except:
    print("Internet illa! localhost test madthini...")
    print(f"localhost -> {socket.gethostbyname('localhost')}")

subdomains = ["www", "mail", "admin", "test", "api", "blog"]
for sub in subdomains:
    full = f"{sub}.{website}"
    try:
        print(f"{full} : FOUND -> {socket.gethostbyname(full)}")
    except:
        print(f"{full} : NOT FOUND")

print("\n========== 2. HTTP GET + HEADERS ==========")
url = "https://example.com"
print(f"GET : {url}")

try:
    req = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(req) as res:
        print(f"Status: {res.status}")
        print(f"Content-Type: {res.headers.get('Content-Type')}")
        print(f"Server: {res.headers.get('Server')}")
        print(f"Cookie: {res.headers.get('Set-Cookie')}")
        print("GET Success!")
except Exception as e:
    print(f"HTTP Error: {e}")

print("\n========== 3. ARP TABLE ==========")
print("ARP = IP -> MAC Address, Layer 2, No Authentication")
try:
    result = subprocess.run(["arp", "-a"], capture_output=True, text=True)
    print(result.stdout)
except Exception as e:
    print(f"ARP Error: {e}")

print("========== LAB DONE ==========")