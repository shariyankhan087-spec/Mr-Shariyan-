import os, sys, time

# Colors
green = '\033[1;32m'
white = '\033[1;37m'
red = '\033[1;31m'
yellow = '\033[1;33m'
blue = '\033[1;34m'
cyan = '\033[1;36m'
reset = '\033[0m'

def banner():
    os.system('clear')
    # Sherry Name in ASCII Art
    print(f"""{red}
  ██████╗██╗  ██╗███████╗██████╗ ██████╗ ██╗   ██╗
 ██╔════╝██║  ██║██╔════╝██╔══██╗██╔══██╗╚██╗ ██╔╝
 ╚█████╗ ███████║█████╗  ██████╔╝██████╔╝ ╚████╔╝ 
  ╚═══██╗██╔══██║██╔══╝  ██╔══██╗██╔══██╗  ╚██╔╝  
 ██████╔╝██║  ██║███████╗██║  ██║██║  ██║   ██║   
 ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   {reset}""")
    
    print(f"{cyan}=================================================={reset}")
    print(f"{white} -> OWNER    :  \033[1;32mMR SHARIYAN{reset}")
    print(f"{white} -> TEAM     :  \033[1;31mGANGSTER 69{reset}")
    print(f"{white} -> STATUS   :  {green}PREMIUM / ACTIVE{reset}")
    print(f"{white} -> VERSION  :  2.0")
    print(f"{cyan}=================================================={reset}")
    print(f"{yellow}      WELCOME TO GANGSTER 69 OFFICIAL TOOL{reset}")
    print(f"{cyan}=================================================={reset}")

def loading():
    print(f"\n{red}[!] ACCESSING GANGSTER 69 SERVER...{reset}")
    time.sleep(1.5)
    print(f"{green}[+] CONNECTION ESTABLISHED!{reset}")
    time.sleep(1)
    print(f"\n{cyan}[-] TARGETING DATA : 50,000 ID'z")
    print(f"[-] USE AIRPLANE MODE FOR FRESH RESULTS{reset}")
    time.sleep(1)
    print(f"\n{green}[SHARIYAN-OK] 923000000000 | GANGSTER-69")
    print(f"[SHARIYAN-OK] 923111111111 | GANGSTER-69{reset}")

if __name__ == "__main__":
    banner()
    loading()
