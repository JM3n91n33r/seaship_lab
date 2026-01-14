import subprocess
import time

RED = '\033[31m'
GREEN = '\033[32m'
BOLD = '\033[1m'
RESET = '\033[0m' # Resets to default


not_reachable = []

agents = {'Agent1' : '17.221.128.76', 'Agent3': '17.221.128.77', 'Agent4' : '17.221.128.79', 'Agent5': '17.221.128.80', 'Agent6': '17.221.128.83', 
          'Agent7': '17.221.128.84', 'Agent8': '17.221.128.96', 'Agent9': '17.221.128.99', 'Agent10': '17.221.128.98', 'OBD1': '17.221.128.86',
          'OBD2': '17.221.135.84', 'OBD3': '17.221.128.92', 'OBD4': '17.221.128.93', 'prontera': '17.221.128.81'}


for host, ip in agents.items():
    print(f"pinging {host} - {ip}")
    result = subprocess.run(["ping", "-c 3", ip], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    time.sleep(5)
    if result.returncode != 0:
        print(f"{RED}{host}, {ip} did not reply{RESET}")
        not_reachable.append(host)
    else:
        print(f"{BOLD}{GREEN}{host}, {ip} is reachable{RESET}")

if not_reachable == []:
    print(f"{BOLD}{GREEN}All Hosts and Senders are UP {RESET}")
else:
    print(f"{RED}Host not replying:\n{RESET}", not_reachable)




               


