import os, time, sys, datetime, socket, platform

# Colors
G = '\033[1;32m' # Green
R = '\033[1;31m' # Red
C = '\033[1;36m' # Cyan
W = '\033[1;37m' # White
Y = '\033[1;33m' # Yellow
B = '\033[1;34m' # Blue
RESET = '\033[0m'

def slow_print(s):
    for char in s:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)

def loading_animation():
    print(f"{G}Starting Myra-O-S System Interface...")
    animation = ["[■□□□□□□□□□]","[■■■□□□□□□□]","[■■■■■□□□□□]","[■■■■■■■□□□]","[■■■■■■■■■□]","[■■■■■■■■■■]"]
    for i in range(len(animation)):
        time.sleep(0.2)
        sys.stdout.write("\r" + G + animation[i % len(animation)])
        sys.stdout.flush()
    print("\n")

def get_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except:
        return "127.0.0.1"

def banner():
    os.system('clear')
    loading_animation()
    
    ip = get_ip()
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    time_now = datetime.datetime.now().strftime("%H:%M:%S")
    
    print(f"{G}")
    print(r"""
    ███╗   ███╗██╗   ██╗██████╗  █████╗ 
    ████╗ ████║╚██╗ ██╔╝██╔══██╗██╔══██╗
    ██╔████╔██║ ╚████╔╝ ██████╔╝███████║
    ██║╚██╔╝██║  ╚██╔╝  ██╔══██╗██╔══██║
    ██║ ╚═╝ ██║   ██║   ██║  ██║██║  ██║
    ╚═╝     ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝
    """)
    print(f"{C}┌──────────────────────────────────────────┐")
    print(f"{C}│ {R}OWNER    {W}: {Y}Psycho Eldon                  {C}│")
    print(f"{C}│ {R}TOOL     {W}: {Y}Myra-O-S Terminal             {C}│")
    print(f"{C}│ {R}IP ADDR  {W}: {G}{ip:<30}{C}│")
    print(f"{C}│ {R}DEVICE   {W}: {G}{platform.machine():<30}{C}│")
    print(f"{C}│ {R}DATE     {W}: {W}{date}   {R}TIME {W}: {time_now}      {C}│")
    print(f"{C}└──────────────────────────────────────────┘")
    slow_print(f"\n{G}[#] {W}System status: {G}Online\n")
    slow_print(f"{G}[#] {W}Welcome Back, {R}Master Psycho Eldon{RESET}\n")

if __name__ == "__main__":
    banner()

