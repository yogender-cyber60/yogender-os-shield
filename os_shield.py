import os
import sys
import time
import psutil
import requests
import subprocess
import ctypes

# 🎨 Screen coloring for Windows and Linux (Pure Red Alert Theme)
if os.name == 'nt':
    os.system('color 04') # Windows Red Text
else:
    print("\033[31m", end="") # Linux Red Text

def is_admin():
    """Checks if the script is running with Administrative / Root privileges."""
    try:
        if os.name == 'nt':
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        else:
            return os.getuid() == 0
    except Exception:
        return False

def elevate_windows_privileges():
    """Triggers the official Windows UAC pop-up to request Admin privileges."""
    if os.name == 'nt':
        if not is_admin():
            print("\n[!] Requesting Administrator Privileges... Please click 'Yes' on the Windows prompt.")
            time.sleep(1.5)
            # FIXED: Added '.windll.' to successfully trigger the Windows UAC pop-up without crashes
            ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
            sys.exit(0)

def print_banner():
    banner = """
┌----------------------------------------------------------------------┐
| [🕵] OS SHIELD ACCESS GRANTED | MODE: XDR | [41 42] | 🔓 KERNEL_STATUS|
├----------------------------------------------------------------------┤
|  ██╗   ██╗ ██████╗  ██████╗ ███████╗███╗   ██╗██████╗ ██████╗  █████╗ |
|  ╚██╗ ██╔╝██╔═══██╗██╔════╝ ██╔════╝████╗  ██║██╔══██╗██╔══██╗██╔══██╗|
|   ╚████╔╝ ██║   ██║██║  ███╗█████╗  ██╔██╗ ██║██║  ██║██████╔╝███████║|
|    ╚██╔╝  ██║   ██║██║   ██║██╔══╝  ██║╚██╗██║██║  ██║██╔══██╗██╔══██║|
|     ██║   ╚██████╔╝╚██████╔╝███████╗██║ ╚████║██████╔╝██║  ██║██║  ██║|
|     ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝|
├----------------------------------------------------------------------┤
|   🛡️  SYSTEM RECONNAISSANCE & ACTIVE PREVENTION [V2.0-STABLE]  🛡️   |
├----------------------------------------------------------------------┤
| [■] MITIGATION ENGINE :: ACTIVE & BLOCKING | [0x90909090]            |
| [■] NETWORK GUARD     :: Live Whitelist Enabled                      |
| [■] DEVELOPER         :: YOGENDER (CYBER SECURITY RESEARCHER)        |
├----------------------------------------------------------------------┤
| [!] SECURITY: UNAUTHORIZED ACCESS WILL TRIGGER IMMEDIATE BLOCK       |
└----------------------------------------------------------------------┘
    """
    print(banner)

BOT_TOKEN = ""
CHAT_ID = ""
seen_connections = set()

def send_telegram_alert(message, reply_markup=None):
    if not BOT_TOKEN or not CHAT_ID or BOT_TOKEN == "skip" or CHAT_ID == "skip":
        return
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    if reply_markup:
        payload["reply_markup"] = reply_markup
    try:
        requests.post(url, json=payload, timeout=5)
    except Exception:
        pass

def get_ip_location_details(ip_address):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip_address}", timeout=4).json()
        if response.get("status") == "success":
            country = response.get("country", "Unknown")
            city = response.get("city", "Unknown")
            isp = response.get("isp", "Unknown")
            lat = response.get("lat")
            lon = response.get("lon")
            
            map_link = f"https://www.google.com/maps?q={lat},{lon}" if lat and lon else "N/A"
            
            location_info = f"\n📍 *LOCATION DETECTED:*\n🌍 Country: {country}\n🏙️ City: {city}\n📡 ISP: {isp}\n🗺️ Live Map: [{map_link}]({map_link})"
            return location_info
    except Exception:
        pass
    return "\n📍 *LOCATION DETECTED:* Details lookup failed or Timeout."

def check_telegram_stop_request():
    if not BOT_TOKEN or not CHAT_ID or BOT_TOKEN == "skip" or CHAT_ID == "skip":
        return False
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    try:
        response = requests.get(url, timeout=5).json()
        if response.get("ok"):
            for update in response.get("result", []):
                callback_query = update.get("callback_query")
                if callback_query and callback_query.get("data") == "stop_tool":
                    send_telegram_alert("🛑 *[STOPPED]* OS Shield has been deactivated remotely via Telegram.")
                    return True
    except Exception:
        pass
    return False

def block_malicious_ip(ip_address):
    try:
        if os.name == 'nt':
            cmd = f'netsh advfirewall firewall add rule name="Yogendra_Shield_Block_{ip_address}" dir=in action=block remoteip={ip_address}'
        else:
            cmd = f'sudo iptables -A INPUT -s {ip_address} -j DROP'
        os.system(cmd)
        print(f"[🔥 FIREWALL ISOLATION] Blocked Malicious Attacker IP: {ip_address}")
    except Exception as e:
        print(f"[-] Firewall Rule Error: {e}")

def monitor_system(block_mode_active, is_background_mode, heartbeat_seconds):
    global seen_connections
    
    if block_mode_active:
        shield_tag = "[⚡ ENFORCEMENT]"
    else:
        shield_tag = "[🔍 AUDIT MODE]"
        
    if is_background_mode and block_mode_active:
        mode_tag = f"{shield_tag}[SILENT BG]"
        stop_keyboard = {
            "inline_keyboard": [[{"text": "🛑 Stop Tool Remote", "callback_data": "stop_tool"}]]
        }
        send_telegram_alert(
            f"🚀 *[ACTIVATED]*\nYogendra OS Shield has successfully started.\n\n*Status:* Active & Protecting.\n*Environment:* {mode_tag}\n*Heartbeat Interval:* Every {heartbeat_seconds // 60} minutes.\nEverything is fully secured! ✅",
            reply_markup=stop_keyboard
        )
    else:
        mode_tag = f"{shield_tag}[FOREGROUND]"
        print(f"\n{mode_tag} ACTIVE :: RUNNING LIVE MONITOR")
    
    last_heartbeat_time = time.time()
    
    if not is_background_mode and block_mode_active:
        print("[ℹ️] Press 'Ctrl + C' to terminate the foreground tool safely.\n")
        
    while True:
        current_time_str = time.strftime("%H:%M:%S")
        
        if is_background_mode and check_telegram_stop_request():
            sys.exit(0)
            
        if not is_background_mode:
            print(f"[{current_time_str}] {mode_tag} Core Kernel Scanning Active...")
        
        current_timestamp = time.time()
        if is_background_mode and block_mode_active and (current_timestamp - last_heartbeat_time >= heartbeat_seconds):
            heartbeat_msg = f"💚 *[YOGENDRA SHIELD - ALIVE]*\nTime: {current_time_str}\nStatus: Active & Protecting.\nEnvironment: {mode_tag}\nEverything is fully secured! ✅"
            send_telegram_alert(heartbeat_msg)
            last_heartbeat_time = current_timestamp
        
        try:
            # LAYER 1: Process Monitoring
            for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
                proc_name = proc.info['name']
                if not proc_name:
                    continue
                
                if proc_name.lower() in ["nc.exe", "netcat.exe"]:
                    alert_msg = f"☠️ *[CRITICAL HACKER ALERT]*\nService/Process: {proc_name.upper()}\nPID: {proc.info['pid']}"
                    if block_mode_active:
                        try: proc.kill() 
                        except Exception: pass
                        if not is_background_mode:
                            print(f"[{current_time_str}] 🚨 [AUTO-KILL] Terminated Malicious Process: {proc_name.upper()} | PID: {proc.info['pid']}")
                        if is_background_mode:
                            alert_msg += "\n[Action: Terminated & Isolated Automatically]"
                            send_telegram_alert(f"🚨 ALERT: {alert_msg}")
                    else:
                        if not is_background_mode:
                            print(f"[{current_time_str}] 🚨 [CRITICAL HACKER TOOL DETECTED] Process: {proc_name.upper()} | PID: {proc.info['pid']}")
                
                elif proc_name.lower() in ["powershell.exe", "cmd.exe"]:
                    cmdline = proc.info['cmdline']
                    cmdline_str = " ".join(cmdline).lower() if cmdline else ""
                    if "hidden" in cmdline_str or "bypass" in cmdline_str:
                        alert_msg = f"☠️ *[CRITICAL HACKER ALERT] Hidden/Bypass Shell!*\nService/Process: {proc_name.upper()}\nPID: {proc.info['pid']}"
                        if block_mode_active:
                            try: proc.kill()
                            except Exception: pass
                            if not is_background_mode:
                                print(f"[{current_time_str}] 🚨 [AUTO-KILL] Terminated Bypass Shell: {proc_name.upper()} | PID: {proc.info['pid']}")
                            if is_background_mode:
                                alert_msg += "\n[Action: Hidden Shell Terminated]"
                                send_telegram_alert(f"🚨 ALERT: {alert_msg}")
                        else:
                            if not is_background_mode:
                                print(f"[{current_time_str}] ⚠️ [SUSPICIOUS BYPASS SHELL DETECTED] Process: {proc_name.upper()} | PID: {proc.info['pid']} | Cmd: {cmdline_str}")

            # LAYER 2: Network Monitoring with Beautiful Port Formatting Checked
            for conn in psutil.net_connections(kind='inet'):
                if conn.status == 'ESTABLISHED' and conn.raddr:
                    remote_ip = conn.raddr.ip
                    remote_port = conn.raddr.port
                    conn_key = f"{remote_ip}:{remote_port}"
                    
                    service_name = "Unknown Service"
                    service_pid = "N/A"
                    try:
                        if conn.pid:
                            service_pid = conn.pid
                            service_name = psutil.Process(conn.pid).name()
                    except Exception:
                        pass
                    
                    # 🛡️ SAFE FILTER: Localhost (127.0.0.1) and Safe Web Ports (80, 443) are completely protected
                    if remote_ip != "127.0.0.1":
                        if remote_port in [80, 443]:
                            if not is_background_mode:
                                # FIXED: Cleaned string formatting to make Port pop out beautifully in normal mode
                                print(f"[{current_time_str}] ➔ [⚠️ WEB SERVICE] Service: {service_name} (PID: {service_pid}) | Destination IP: {remote_ip} | [🔌 PORT: {remote_port}]")
                        else:
                            if conn_key not in seen_connections:
                                seen_connections.add(conn_key)
                                
                                if not is_background_mode:
                                    # FIXED: Port layout prioritized here for instant critical eye detection
                                    print(f"[{current_time_str}] ➔ [☠️ CRITICAL CONNECTION] Service: {service_name} (PID: {service_pid}) | Remote IP: {remote_ip} | [🚨 TARGET PORT: {remote_port}]")
                                
                                if block_mode_active:
                                    block_malicious_ip(remote_ip)
                                    if is_background_mode:
                                        location_data = get_ip_location_details(remote_ip)
                                        alert_msg = f"🚨 *[YOGENDRA SHIELD - ACTION TAKEN]*\n🔥 Firewall Status: IP Completely Blocked!\n👤 Background Service: {service_name}\n🆔 Process PID: {service_pid}\n🌐 Destination IP: {remote_ip}\n🔌 Targeted Port: {remote_port}{location_data}"
                                        send_telegram_alert(alert_msg)
                                
        except Exception:
            pass
            
        time.sleep(5)

if __name__ == "__main__":
    if len(sys.argv) > 5 and sys.argv[1] == '--hidden':
        is_block_enabled = sys.argv[2] == 'True'
        seconds = int(sys.argv[3])
        BOT_TOKEN = sys.argv[4]
        CHAT_ID = sys.argv[5]
        monitor_system(block_mode_active=is_block_enabled, is_background_mode=True, heartbeat_seconds=seconds)
        sys.exit(0)
        
    try:
        print_banner()
        
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(" [1] STEP 1: SELECT YOUR PROTECTION PROFILE:")
        print("  [1] NORMAL SECURITY MODE (Monitor & Live Terminal Alert Only)")
        print("      --> Runs entirely on this live terminal. No Telegram alerts will be sent.")
        print("          Press Ctrl+C to disconnect.")
        print("  [2] FULL BLOCKING MODE (Active Firewall Mitigation + Automation Option)")
        print("      --> Active enforcement mode. Requires Admin/Root privileges.")
        print("          Kills malicious tools, blocks IPs, tracks location, and protects system.")
        print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        sec_choice = input("➔ Enter Choice Number [1 or 2]: ").strip()
        is_block_enabled = (sec_choice == '2')
        
        if not is_block_enabled:
            monitor_system(block_mode_active=False, is_background_mode=False, heartbeat_seconds=3600)
        else:
            # ⚡ UAC Elevation check for Windows & Linux Root check
            if os.name == 'nt' and not is_admin():
                elevate_windows_privileges()
            elif os.name != 'nt' and not is_admin():
                print("\n[❌] ERROR: Root privileges required for Full Blocking Mode. Please re-run using 'sudo'.")
                sys.exit(1)
                
            print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(" [2] STEP 2: SELECT RUNNING ENVIRONMENT FOR FULL BLOCKING:")
            print("  [1] FOREGROUND INTERACTIVE (Run live on this terminal screen - No Telegram Setup)")
            print("  [2] BACKGROUND SILENT MODE (Hide terminal and route notifications to Telegram)")
            print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            env_choice = input("➔ Enter Choice Number [1 or 2]: ").strip()
            
            # 🛠️ FIXED: Telegram Setup will ONLY trigger if user chooses Background Silent Mode (Option 2)
            if env_choice == '2':
                print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                print(" 🔐 TELEGRAM CONFIGURATION SETUP (Required for Background Mode):")
                BOT_TOKEN = input("➔ Enter Your Telegram Bot Token: ").strip()
                CHAT_ID = input("➔ Enter Your Telegram Chat ID: ").strip()
                print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                
                print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                print(" [3] STEP 3: TELEGRAM HEARTBEAT INTERVAL (Notification Frequency):")
                print("  [1] Every 30 Minutes")
                print("  [2] Every 1 Hour")
                print("  [3] Every 2 Hours")
                print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                timer_choice = input("➔ Choose Interval Option [1, 2 or 3]: ").strip()
                
                if timer_choice == '1': seconds = 1800
                elif timer_choice == '3': seconds = 7200
                else: seconds = 3600
                
                print(f"\n[⚡] Detaching terminal and shifting to Background Mode safely...")
                time.sleep(1.5)
                
                if os.name == 'nt':
                    subprocess.Popen([sys.executable.replace("python.exe", "pythonw.exe"), __file__, '--hidden', str(is_block_enabled), str(seconds), BOT_TOKEN, CHAT_ID], creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    subprocess.Popen(["nohup", sys.executable, __file__, "--hidden", str(is_block_enabled), str(seconds), BOT_TOKEN, CHAT_ID], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                sys.exit(0)
            else:
                # Runs in Foreground Blocking Mode without forcing Telegram config setup
                monitor_system(block_mode_active=is_block_enabled, is_background_mode=False, heartbeat_seconds=3600)
            
    except KeyboardInterrupt:
        if os.name != 'nt':
            print("\033[0m", end="")
        print("\n[-] OS Shield Deactivated via Terminal Keyboard Interruption.")
        sys.exit(0)