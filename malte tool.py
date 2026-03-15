import os
import requests
import socket
import subprocess
import webbrowser
from colorama import Fore, Back, Style, init
import pyfiglet
import time
import sys

init(autoreset=True)

# -------------------- Utilitaires --------------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def animated_banner(text):
    banner = pyfiglet.figlet_format(text, font="slant")
    for line in banner.split("\n"):
        print(Fore.MAGENTA + line)
        time.sleep(0.05)
    print(Fore.CYAN + "      Tool OSINT / MALTES TOOLS\n")

def loading(text="Chargement"):
    print(Fore.YELLOW + text, end="")
    for _ in range(5):
        print(".", end="", flush=True)
        time.sleep(0.2)
    print("\n")

def slow_print(text, color=Fore.GREEN, delay=0.02):
    for char in text:
        print(color + char, end="", flush=True)
        time.sleep(delay)
    print()

# -------------------- Fonctions --------------------
def ip_lookup():
    ip = input(Fore.CYAN + "🌐 Entrez l'IP : ")
    loading("Recherche IP")
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}").json()
        if data['status'] != 'success':
            slow_print("❌ IP invalide ou introuvable !", Fore.RED)
            return
        print(Fore.GREEN + "╔═════════════ RESULTAT IP ═════════════╗")
        print(f"║ 🌍 Pays       : {data.get('country')}")
        print(f"║ 🏙 Ville      : {data.get('city')}")
        print(f"║ 📍 Région     : {data.get('regionName')}")
        print(f"║ 📮 Code Postal: {data.get('zip')}")
        print(f"║ 📡 ISP       : {data.get('isp')}")
        print(f"║ 📌 Latitude  : {data.get('lat')}")
        print(f"║ 📌 Longitude : {data.get('lon')}")
        print("╚═══════════════════════════════════════╝")
    except Exception as e:
        slow_print(f"Erreur : {e}", Fore.RED)

def ping_ip():
    ip = input(Fore.CYAN + "📡 Entrez l'IP à ping : ")
    print(Fore.YELLOW + "\nPing en cours...\n")
    try:
        if os.name == "nt":
            subprocess.run(["ping", ip])
        else:
            subprocess.run(["ping", "-c", "4", ip])
    except Exception as e:
        slow_print(f"Erreur ping : {e}", Fore.RED)

def dns_lookup():
    domain = input(Fore.CYAN + "🔎 Domaine : ")
    try:
        ip = socket.gethostbyname(domain)
        slow_print(f"IP du domaine : {ip}", Fore.GREEN)
    except Exception as e:
        slow_print(f"Erreur DNS : {e}", Fore.RED)

def my_ip():
    try:
        ip = requests.get("https://api.ipify.org").text
        slow_print(f"🌐 Ton IP publique : {ip}", Fore.GREEN)
    except Exception as e:
        slow_print(f"Erreur : {e}", Fore.RED)

def local_ip():
    try:
        hostname = socket.gethostname()
        ip_local = socket.gethostbyname(hostname)
        slow_print(f"💻 IP locale : {ip_local}", Fore.GREEN)
    except Exception as e:
        slow_print(f"Erreur IP locale : {e}", Fore.RED)

def discord():
    slow_print("Ouverture du Discord...", Fore.MAGENTA)
    webbrowser.open("https://discord.gg/TONLIEN")

def scan_ports():
    ip = input(Fore.CYAN + "🛠 Entrez l'IP à scanner (top 20 ports) : ")
    slow_print("Scan en cours...", Fore.YELLOW)
    try:
        for port in range(1, 21):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)
            result = sock.connect_ex((ip, port))
            if result == 0:
                slow_print(f"Port {port} ouvert", Fore.GREEN)
            sock.close()
    except Exception as e:
        slow_print(f"Erreur scan ports : {e}", Fore.RED)

# -------------------- Menu --------------------
def main():
    while True:
        clear()
        animated_banner("MALTES TOOLS")
        print(Fore.CYAN + "[1] Localiser IP")
        print("[2] Ping IP")
        print("[3] DNS Lookup")
        print("[4] Voir mon IP")
        print("[5] IP locale / LAN")
        print("[6] Scan ports (1-20)")
        print("[7] Discord")
        print("[0] Quitter")

        choice = input(Fore.YELLOW + "\nChoix : ")

        if choice == "1":
            ip_lookup()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "2":
            ping_ip()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "3":
            dns_lookup()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "4":
            my_ip()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "5":
            local_ip()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "6":
            scan_ports()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "7":
            discord()
            input(Fore.CYAN + "\nAppuie sur Entrée pour continuer...")
        elif choice == "0":
            slow_print("Au revoir !", Fore.MAGENTA)
            break
        else:
            slow_print("❌ Choix invalide !", Fore.RED)
            time.sleep(1)

if __name__ == "__main__":
    main()
