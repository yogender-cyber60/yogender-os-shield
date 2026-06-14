# 🛡️ YOGENDRA OS SHIELD [V2.0-STABLE] — OFFICIAL GUIDE

> ⚠️ **IMPORTANT NOTE FIRST:** Aapke laptop ya computer me **Python pahle se install hona chahiye**. Agar nahi hai, toh please pehle Python install kar lo, uske baad hi niche diye gaye steps follow karna.

---------

## 🎯 TOOL FEATURES AT A GLANCE

* 🛡️ Normal Live Audit & Full Auto-Blocking (Anti-Backdoor Kill Engine)
* 🌙 Foreground Interactive Mode & Silent Background Mode
* 🤖 Live Telegram Alerts & Heartbeat Status Notifications (`💚`)
* 🌍 Hacker Geolocation Tracking with Direct Google Maps Link
* 🛑 Remote Control Kill Switch via Telegram Button & Safe Ports Whitelisting

---

## 📥 [QUICK START] :: HOW TO DOWNLOAD & INSTALL

Aap is tool ko Windows ya Linux dono me aasani se download kar sakte hain. Niche diye gaye tarike ko follow karein:

### 🪟 METHOD 1: FOR WINDOWS USERS (Easiest Way)
1. Is GitHub page ke upar right side me bane **`🟩 Code`** ke green button par click karein.
2. Niche aane wale option me **`Download ZIP`** par click karke file download kar lein.
3. Download hone ke baad, `Yogender-os-shield.zip` file par right-click karke use **Extract** (Unzip) kar lein.
4. Folder ke andar jakar CMD kholein aur aage ke steps follow karein.

### 🐧 METHOD 2: FOR LINUX / KALI LINUX USERS (One-Click Setup)

Apna Terminal kholein aur in commands ko ek-ek karke run karein:

```bash
# 1. Tool ko GitHub se clone karein
git clone [https://github.com/YOUR_USERNAME/Yogender-os-shield.git](https://github.com/YOUR_USERNAME/Yogender-os-shield.git)
cd Yogender-os-shield

# 2. Installer ko permission dein aur run karein
chmod +x install.sh
./install.sh

# 3. Tool start karein
sudo python3 os_shield.py

## 📢 [SECTION 1] :: ZAROORI LIBRARIES (INSTALLATION)

Tool ke network scanning engine ko active karne ke liye aapko yeh libraries install karni padegi. Apna CMD ya Terminal kholo aur is command ko run karo:

```bash
pip install psutil requests
(==🚨 ATTENTION:== Is command ko skip mat karna, warna tool start hote hi error de dega!)

🖥️ [SECTION 2] :: TOOL KO RUN KARNE KI COMMANDS
System firewall ko access karne aur hacker ki process ko jaan se maarne (Kill) ke liye tool ko Admin/Root power ke sath run karna zaroori hai. Aapke Desktop par jo file hai, uske mutabik sahi commands niche di gayi hain:

🪟 For Windows Users (Run on CMD):

Bash
python OS_Shield.py
🐧 For Linux / Kali Linux Users (Run on Terminal):

Bash
sudo python3 OS_Shield.py
⚙️ [SECTION 3] :: SECURITY MODES & ALL OPTIONS (STEP-BY-STEP)
Jab aap tool ko run karoge, toh aapke samne Step-by-Step Options aayenge. Ek-ek option ka kaam niche samjho:

🔥 STEP 1: SECURITY PROFILE CHUNNA
🔵 Press 1 ➔ [NORMAL SECURITY MODE] (Live Audit)

Yeh kya karega?: Yeh system par koi pabandi nahi lagayega, sirf ek digital CCTV camera ki tarah kaam karega.

Kya-kya dikhega?: Har 5 second me screen par live process ka naam, uski Unique PID, Attacker IP aur bracket me uska [🔌 PORT] number saaf-saaf alag se print karega.

Close kaise kare?: Is live screen ko rokne ke liye keyboard par seedhe Ctrl + C daba dena.

🔴 Press 2 ➔ [FULL BLOCKING MODE] (Auto-Defender)

Yeh kya karega?: Yeh hacker ke aate hi uski backdoor process ko KILL karega aur uski IP ko system firewall me block kar dega.

Windows Pop-up: 2 dabate hi screen par windows ka asli UAC (Yes/No) Pop-up aayega, aapko Yes par click karna hi padega.

📡 STEP 2: RUNNING ENVIRONMENT (Agar Option 2 chuna hai toh)
🖥️ Press 1 ➔ [FOREGROUND INTERACTIVE] (Live Screen)

Yeh kya karega?: Tool aapke samne terminal screen par hi live chalta rahega.

💡 Advantage: Isme koi Telegram Token ya Chat ID nahi chahiye. Bina kisi extra input ke yeh turant local mode me start ho jata hai.

🌙 Press 2 ➔ [BACKGROUND SILENT MODE] (Gayab Mode)

Yeh kya karega?: Ise chunte hi aapki terminal screen poori tarah gayab (Hide) ho jayegi. Agar aap kali window ko upar se cross [X] se band bhi kar doge, toh bhi yeh background me 24 ghante pehredari karta rahega.

Requirement: Isme aapko Telegram Bot Token aur Chat ID enter karni hogi taki aapke phone par alerts aa sakein.

🤖 [SECTION 4] :: TELEGRAM BOT & CHAT ID SETUP (2 MINUTE GUIDE)
Agar aap upar se Background Silent Mode (Option 2) chunte ho, toh Telegram details aise nikalein:

🔑 Bot Token Nikalna:

Telegram par @BotFather search karo (blue tick wala).

Start dabakar command bhejo: /newbot

Bot ko koi bhi naam do aur last me "bot" lagakar username do (Jaise: Yogender_Shield_bot).

BotFather aapko ek lamba API Token bhejega.

==💡 EXAMPLE (Yeh Dekho):== BotFather se aaya hua Token dekhne me bilkul aisa lagta hai:

1234567890:ABCdefGhIJKlmNoPQRsTUVwxyZ-example123

(Aapko sirf aur sirf yeh lambi string hi copy karni hai aur Tool me enter maarni hai!)

🆔 Chat ID Nikalna:

Telegram par @GetMyIDBot search karo aur Start dabao.

Woh jo number bhejega, woh aapki Current chat ID hai.

==💡 EXAMPLE (Yeh Dekho):== Chat ID dekhne me bilkul aisi numbers wali hoti hai:

987654321

(Aapko sirf yeh number copy karke Tool me enter maarna hai!)

🔴 CRITICAL STEP: Apne naye banaye bot ke chat box me jakar Start button zaroor daba dena, warna message phone par nahi aayega!

💚 [SECTION 5] :: NOTIFICATION TIMING SET KARNA (STEP 3)
Telegram details dalne ke baad aap khud chunoge ki aapko kitni-kitni der me status notification chahiye:

Press 1 ➔ Har 30 Minutes me phone par Green Heart (💚) ka status message aayega.

Press 2 ➔ Har 1 Hour me phone par Green Heart (💚) ka status message aayega.

Press 3 ➔ Har 2 Hours me phone par Green Heart (💚) ka status message aayega.

🚀 INSTANT UPDATE: Tool background me jaate hi sabse pehle aapke paas 🚀 [ACTIVATED] ka ek welcome message bhejega taki aapko confirm ho jaye ki security safely start ho gayi hai.

🌍 [SECTION 6] :: LIVE GEOLOCATION & GOOGLE MAPS TRACKING
Yeh kya karega?: Jaise ki koi hacker aapke system par attack karega ya backdoor chalayega, tool uski process ko kill karne ke sath-sath uski IP ko back-track karega.

Telegram Alert: Aapke phone par jo alert aayega, usme hacker ka Country (Desh), City (Shehar), aur uska ISP (Internet Provider) likha hoga.

==🎯 GOOGLE MAPS LINK:== Alert ke sath tool khud-b-khud ek Live Google Maps Link banakar bhejega. Aap phone se us link par click karke seedhe Google Maps par hacker ki location dekh sakte ho!

🛑 [SECTION 7] :: REMOTE CONTROL KILL SWITCH FEATURE
Yeh kaise kaam karta hai?: Agar aap ghar se bahar ho aur laptop par chal rahe background tool ko band karna chahte ho, toh laptop ko chhone ki bhi zaroorat nahi hai.

Action: Telegram par aaye kisi bhi alert message ke niche bane 🛑 Stop Tool Remote button ko apne phone se bas ek baar touch kar do.

Result: Background me chal raha tool aapke laptop me apne aap safely close ho jayega!

🔒 [SECTION 8] :: ANTI-FALSE POSITIVE FILTER (SAFE PORTS)
Kaam: Tool ke andar Safe Port Whitelisting ka strict rule laga hai.

Fayda: Aapka Google Chrome, YouTube, normal browsing ya Windows Update hamesha Port 80 aur Port 443 par chalte hain, isliye tool inhein kabhi block nahi korea. Aapka normal kaam ekdam makkhan ki tarah chalta rahega. Tool apni talwar sirf tab uthayega jab koi unknown hacker port (jaise 4444, 8080) connect hone ki koshish karega.
---

## 🔒 [SECTION 9] :: PRIVACY & SECURITY POLICY (100% SAFE)

Cyber Security professional ka tool hai, isliye transparent hona zaroori hai. Is tool ko chalate waqt aapki privacy aur data bilkul safe hain:

* 🚫 **NO DATA COLLECTION:** Yeh tool aapka koi bhi personal data, files, ya password kisi bhi server par nahi bhejta.
* 🛰️ **LOCAL ENGINE:** Network scanning aur process killing ka saara kaam aapke hi laptop/computer ke andar locally hota hai.
* 🤖 **TELEGRAM ENCRYPTION:** Jo bhi hacker ke alerts aate hain, woh seedhe Telegram ke secure API ke zariye aapke hi personal phone par jaate hain. Beech me koi teesra server nahi hai.
* 🗺️ **GEOLOCATION PRIVACY:** Hacker ki location track karne ke liye sirf public IP-API ka use kiya jata hai. Aapke system ki koi bhi private jaankari leak nahi hoti.

---
👨‍💻 Developer
Developed by YOGENDER (Cyber Security Researcher & Engineer)

Securing the Core Kernel, One Socket at a Time. 🛡️