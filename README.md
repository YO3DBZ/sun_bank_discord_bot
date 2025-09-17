# 🏦 Discord Bank Bot

A simple **Discord bot** that connects to the **SunBank API** and manages virtual bank accounts for Discord users.  
It allows users to create accounts, check balances, claim existing accounts, and view leaderboards.  
Admins can refresh balances, and all account data is cached locally in a JSON file.

---

## ✨ Features
- 🔑 **Account Creation** – Create a new bank account linked to your Discord user.  
- 💰 **Balance Check** – Check your current balance from the API.  
- 🏆 **Leaderboard** – Displays the top 10 users with the highest balance.  
- 📥 **Claim Account** – Claim an existing SunBank account and link it to your Discord user.  
- 🔄 **Auto Refresh** – Balances are refreshed every hour automatically.  
- 🛠️ **Admin Refresh** – Manually refresh all balances with `!refresh`.  
- 📩 **Welcome DM** – New members receive a welcome message when joining the server.  
- 💾 **Safe Exit** – On shutdown (`CTRL + C` or Docker stop), the bot saves all data to the JSON file.  

---

## ⚙️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/your-username/discord-bank-bot.git
cd discord-bank-bot
```

### 2. Create a `.env` file

Create a file named `.env` in the project root:

```
DISCORD_TOKEN=your_discord_bot_token
SUNBANK_KEY=your_api_key
API_BASE=https://your-api.com
BANK_FILE=bank.json
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the bot

```bash
python main.py
```

---

## 🐳 Running with Docker

Build the Docker image:

```bash
docker build -t discord-bank-bot .
```

Run the container:

```bash
docker run -d --name my-bot --env-file .env discord-bot
```

This mounts the local `bank.json` so balances are persisted.

---

## 📜 Commands

| Command                         | Description                                               |
| ------------------------------- | --------------------------------------------------------- |
| `!hello`                        | Greets the user                                           |
| `!create <username> <password>` | Creates a new bank account                                |
| `!balance <username>`           | Shows the balance of a given account                      |
| `!leaderboard`                  | Displays the top 10 users with the most balance           |
| `!claim <username> <password>`  | Links an existing SunBank account to your Discord account |
| `!refresh` (admin only)         | Manually refreshes all balances from the API              |

---

## 📂 Project Structure

```
.
├── main.py          # Main bot script
├── requirements.txt # Python dependencies
├── Dockerfile       # Docker setup
├── .env             # Environment variables (not in repo)
└── bank.json        # Cached bank data
```

---

## 🚨 Notes

* Make sure your **SunBank API** is running and reachable at the `API_BASE` URL.
* The bot requires the following **Discord Intents**:

  * `MESSAGE CONTENT INTENT`
  * `MEMBERS INTENT`
* `bank.json` must be writable for data persistence.


