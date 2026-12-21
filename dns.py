# dns.py
import socket

website = "google.com"
ip = socket.gethostbyname(website)
print(f"{website} -> IP Address: {ip}")

subdomains = ["www", "mail", "admin", "test", "api", "blog"]

print("\nSubdomain check madthini...")
for sub in subdomains:
    full = f"{sub}.{website}"
    try:
        sub_ip = socket.gethostbyname(full)
        print(f"{full} : FOUND -> {sub_ip}")
    except:
        print(f"{full} : NOT FOUND")