# TV Stream Manager Bot Setup on Ubuntu 22.04

This guide explains how to set up and run your Selenium bot on an Ubuntu 22.04 server with:

- Python virtual environment  
- Chrome and ChromeDriver  
- Headless Chrome for SSH servers  
- Automatic restart on crash and server reboot using systemd  

---

## 1. Update System

```bash
sudo apt update && sudo apt upgrade -y
```

---

## 2. Install Required Dependencies

```bash
sudo apt install -y wget unzip xvfb libxi6 libnss3 libxss1 libxkbfile1 libgtk-3-0 \
    libasound2 fonts-liberation libgbm1 gconf-service gconf2 gconf2-common
```

- These packages are required for Chrome to run headless.

---

## 3. Install Google Chrome

```bash
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo apt install -y ./google-chrome-stable_current_amd64.deb
```

Check Chrome installation:

```bash
which google-chrome
google-chrome --version
```

---

## 4. Create a Python Virtual Environment

```bash
sudo apt install -y python3-venv python3-pip
python3 -m venv ~/selenium_env
source ~/selenium_env/bin/activate
```

---

## 5. Install Python Packages

```bash
pip install --upgrade pip
pip install selenium chromedriver-autoinstaller
```

- `chromedriver-autoinstaller` automatically installs the correct ChromeDriver for your Chrome version.


## 7. Test Your Bot

Activate your virtualenv and run:

```bash
source ~/selenium_env/bin/activate
python ~/bot.py
```

- If the bot works without errors → you are ready for systemd setup.

---

## 8. Create systemd Service

Create the systemd service file:

```bash
sudo nano /etc/systemd/system/bot.service
```

Paste:

```ini
[Unit]
Description=Selenium Bot Service
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root
ExecStart=/root/selenium_env/bin/python3 /root/bot.py
Restart=always
RestartSec=5
Environment=PATH=/root/selenium_env/bin:/usr/bin:/bin

[Install]
WantedBy=multi-user.target
```

**Notes:**

- `Restart=always` → restart if the bot crashes  
- `RestartSec=5` → wait 5 seconds before restart  
- `ExecStart` → path to Python in your virtualenv  

---

### Optional Wrapper Script for Virtualenv

If systemd fails to activate virtualenv, create `/root/run_bot.sh`:

```bash
#!/bin/bash
source /root/selenium_env/bin/activate
python /root/bot.py
```

Make it executable:

```bash
chmod +x /root/run_bot.sh
```

Then change `ExecStart` in `bot.service` to:

```
ExecStart=/root/run_bot.sh
```

This ensures the virtualenv is activated properly.

---

## 9. Enable and Start the Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable bot.service
sudo systemctl start bot.service
```

---

## 10. Check Status and Logs

```bash
sudo systemctl status bot.service
sudo journalctl -u bot.service -f
```

- `-f` shows live logs.  

---

## 11. Reboot Test

```bash
sudo reboot
```

- After reboot, your bot will automatically start in the background.  
- It will also **restart automatically if it crashes**.

---

✅ **Congratulations!**  
Your Selenium bot is now running **headless on Ubuntu 22.04**, inside a **virtual environment**, with **automatic restart and startup after reboo