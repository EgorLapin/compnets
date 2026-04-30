import csv
import subprocess
import re
import platform

from ping3 import ping

DOMAINS = [
    "google.com",
    "yandex.ru",
    "github.com",
    "python.org",
    "stackoverflow.com",
    "wikipedia.org",
    "openai.com",
    "amazon.com",
    "microsoft.com",
    "apple.com",
]


def system_ping(host):
    system = platform.system().lower()
    count_param = "-n" if system == "windows" else "-c"
    command = ["ping", count_param, "1", host]

    result = subprocess.run(
        command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )

    output = result.stdout.lower()
    ttl_match = re.search(r"ttl[=\s](\d+)", output)
    ttl = int(ttl_match.group(1)) if ttl_match else None

    if system == "windows":
        loss_match = re.search(r"\((\d+)% loss\)", output)
    else:
        loss_match = re.search(r"(\d+)% packet loss", output)

    packet_loss = int(loss_match.group(1)) if loss_match else 100
    reachable = result.returncode == 0
    return ttl, packet_loss, reachable


results = []

for domain in DOMAINS:
    rtt = ping(domain, timeout=2)
    rtt_ms = round(rtt * 1000, 2) if rtt is not None else None
    ttl, packet_loss, reachable = system_ping(domain)

    results.append(
        {
            "domain": domain,
            "rtt_ms": rtt_ms,
            "ttl": ttl,
            "packet_loss": packet_loss,
            "reachable": reachable,
        }
    )


with open("ping_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["domain", "rtt_ms", "ttl", "packet_loss", "reachable"]
    )
    writer.writeheader()
    writer.writerows(results)

"""
1. import csv - сначала встроенные
2. 
3. import requests - скачанные
4. 
5. from .apps.namedir.namefile import somefunc - внутрипроектные
6. 
7. 
8. #my code

some_value_a = input()
SomeValueB=input()
Так не троллят. Всё в одном стиле надо

Books = []
for i in Books: #чё такое i? лучше book

def calculate():
    a = 5 + 10
    return a        #здесь a просто не нужна
    return 5 + 10   #можно

ssh - сложна 

black .     #это линтёр
flake8      #
precommit   #git add . #запускает black . и flake8
"""
# ssh e.lapin@84.237.51.129 -p 10023
