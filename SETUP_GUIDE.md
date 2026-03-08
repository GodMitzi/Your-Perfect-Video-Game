# 🎮 Game Quiz Bot - Complete Setup Guide

This guide walks you through every step to get your Discord game recommendation bot running, even if you've never coded before.

**Good news:** The bot uses the FreeToGame API, which requires **no signup and no API key** – you only need a Discord bot token!

---

## Part 1: Get Your Discord Bot Token

### Step 1.1: Create a Discord Application and Bot

1. **Open your web browser** and go to: https://discord.com/developers/applications
2. **Log in** with your Discord account (create one at discord.com if needed).
3. **Click the "New Application" button** (top right).
4. **Enter a name** (e.g. "Game Quiz Bot") and click "Create".
5. **Click "Bot"** in the left sidebar.
6. **Click "Reset Token"** or **"Add Bot"** if this is a new app.
7. **Copy the token** and save it somewhere safe (like Notepad). You will NOT see it again!
   - ⚠️ **Never share this token** – anyone with it can control your bot.

### Step 1.2: Enable Bot Permissions for Slash Commands

1. Still in the Discord Developer Portal, click **"OAuth2"** → **"URL Generator"** in the left sidebar.
2. Under **SCOPES**, check:
   - `bot`
   - `applications.commands`
3. Under **BOT PERMISSIONS**, check:
   - `Send Messages`
   - `Embed Links`
   - `Use Slash Commands` (or "Use Application Commands" if you see that instead)
   - `Read Message History`
4. **Copy the generated URL** at the bottom. You'll use this to invite the bot to your server.

### Step 1.3: Invite the Bot to Your Discord Server

1. **Paste the copied URL** into your browser and press Enter.
2. **Choose your server** from the dropdown and click "Authorize".
3. Complete the captcha if asked.
4. The bot will appear in your server (shown as offline until it's running).

> **That's it for Part 1!** No game API key needed – the bot uses FreeToGame.com's free public API.

---

## Part 2: Set Up the Bot on Your Computer (Local Testing)

### Step 2.1: Install Python

1. Go to: https://www.python.org/downloads/
2. **Download Python 3.11** (or the latest 3.11.x).
3. **Run the installer** and **check the box** that says "Add Python to PATH".
4. Click **"Install Now"**.
5. **Restart your computer** (or at least close and reopen any open terminals).

### Step 2.2: Open a Terminal (Command Prompt)

- **Windows**: Press `Win + R`, type `cmd`, press Enter.
- Or search for "Command Prompt" or "PowerShell" in the Start menu.

### Step 2.3: Go to Your Project Folder

In the terminal, type (replace the path with your actual folder):

```
cd c:\Users\ivria\work
```

Press Enter.

### Step 2.4: Create a Virtual Environment (Optional but Recommended)

```
python -m venv venv
```

Then activate it:

- **Windows (Command Prompt)**: `venv\Scripts\activate`
- **Windows (PowerShell)**: `.\venv\Scripts\Activate.ps1`

You should see `(venv)` at the start of the line.

### Step 2.5: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2.6: Create Your .env File

**Option A – Use the example file (easiest):**

1. In your project folder, copy the `.env.example` file.
2. Rename the copy to `.env` (exactly).
3. Open `.env` in Notepad and replace the placeholder with your real Discord bot token.

**Option B – Create from scratch:**

1. Create a new text file in `c:\Users\ivria\work` and name it `.env` (with the dot at the start).
   - In Windows Explorer, you may need to enable "File name extensions" in the View tab to rename properly.
2. Open it in Notepad and paste:

```
DISCORD_BOT_TOKEN=paste_your_discord_bot_token_here
```

3. Replace the placeholder with your real Discord bot token.
4. Save and close the file.

### Step 2.7: Run the Bot

```
python bot.py
```

If everything is correct, you should see: `Logged in as YourBotName`.

Test it in Discord by typing `/gamequiz` in a channel where the bot can see messages.

---

## Part 3: Deploy to Railway (24/7 Hosting – Free Tier)

Railway lets your bot run 24/7 without keeping your PC on.

### Step 3.1: Create a Railway Account

1. Go to: https://railway.app/
2. Click **"Start a New Project"** or **"Login"**.
3. Sign up with **GitHub** (recommended) or email.

### Step 3.2: Put Your Code on GitHub

1. Create an account at https://github.com if you don't have one.
2. Create a **new repository** (e.g. "game-quiz-bot").
3. Install **Git** from https://git-scm.com/ if needed.
4. In your terminal (from your project folder):

   ```
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

   Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your GitHub username and repo name.

### Step 3.3: Deploy on Railway

1. In Railway, click **"New Project"**.
2. Choose **"Deploy from GitHub repo"**.
3. Connect your GitHub account and select your repository.
4. Railway will detect Python and try to deploy.
5. Click on your service (the box that appeared) and open **"Variables"**.
6. Add **only this variable**:
   - `DISCORD_BOT_TOKEN` = your Discord bot token
7. Go to **"Settings"** and ensure the **Start Command** is: `python bot.py`
8. Click **"Deploy"** or wait for the auto-deploy to finish.

Your bot should now be online 24/7. Test `/gamequiz` again in Discord.

---

## Part 4: Alternative – Deploy to Render (24/7 Hosting – Free Tier)

### Step 4.1: Create a Render Account

1. Go to: https://render.com/
2. Sign up with **GitHub**.

### Step 4.2: Create a Background Worker

1. In the Render dashboard, click **"New +"** → **"Background Worker"**.
2. Connect your GitHub repo (or use the same repo as above).
3. Configure:
   - **Name**: `gamequiz-bot`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
4. Under **Environment Variables**, add **only this variable**:
   - `DISCORD_BOT_TOKEN` = your Discord bot token
5. Click **"Create Background Worker"**.

Render will build and run your bot. It may take a few minutes. Once deployed, your bot will stay online.

> **Note:** On Render's free tier, background workers can spin down after 15 minutes of no activity. Railway's free tier may have similar limits. If your bot goes offline, just open your Render/Railway dashboard and the service will wake up, or consider upgrading for true 24/7 uptime.

---

## Troubleshooting

| Problem | Solution |
|--------|----------|
| "DISCORD_BOT_TOKEN is not set" | Check your `.env` file or Railway/Render environment variables. Make sure there are no extra spaces. |
| Bot doesn't respond to /gamequiz | Ensure you invited the bot with the `applications.commands` scope. Wait a few minutes for slash commands to sync. |
| "Couldn't find a matching game" | The FreeToGame API may be temporarily busy. Try again in a minute. No API key is needed. |
| Bot goes offline on Railway/Render | Free tiers may sleep after inactivity. Check the service logs for errors. |

---

## Summary Checklist

- [ ] Discord application created
- [ ] Bot token copied and saved
- [ ] Bot invited to server with `bot` and `applications.commands` scopes
- [ ] Python installed and in PATH
- [ ] `.env` file created with DISCORD_BOT_TOKEN
- [ ] `pip install -r requirements.txt` run
- [ ] Bot runs locally with `python bot.py`
- [ ] Code pushed to GitHub
- [ ] Deployed on Railway or Render with DISCORD_BOT_TOKEN set
