import discord
from discord.ext import commands
from discord.ext import tasks
import logging
from dotenv import load_dotenv
import os
import json
import requests


load_dotenv()

#env variabiles
BANK_FILE = os.getenv('BANK_FILE')
SUNBANK_KEY = os.getenv('SUNBANK_KEY')
TOKEN = os.getenv('DISCORD_TOKEN')
API_BASE = os.getenv('API_BASE')



default_balance = 100

discord_user_created_bank =[]

def load_bank():
    global discord_user_created_bank
    try:
        with open(BANK_FILE, "r") as f:
            discord_user_created_bank = json.load(f)
        print("Loaded bank data:", discord_user_created_bank)
    except (FileNotFoundError, json.JSONDecodeError):
        discord_user_created_bank = []
        print("No existing bank data found, starting fresh.")

def save_bank():
    with open(BANK_FILE, "w") as f:
        json.dump(discord_user_created_bank, f, indent=4)
    print("Saved bank data:", discord_user_created_bank)

#creating the bank account
def create_bank_account(user, pw, discord_user, override):
    print(f"Creating Bank Account for {user}")
    if not override:
        for x in discord_user_created_bank:
            if x["discord_id"] == str(discord_user.id):
                print(f"Bank account already exists for {discord_user}")
                return False, {"message": "Bank Account already exists"}
    try:
        response = requests.post(
            f"{API_BASE}/createUser",
            headers={"Content-Type": "application/json"},
            json={
                "username": user,
                "password": pw,
                "initialBalance": default_balance,
                "apiKey": SUNBANK_KEY
            }
        )
        data = response.json()
        print("Status:", response.status_code)
        print("Response:", data)
        if data.get("success") is True:
            discord_user_created_bank.append({
                "discord_id": str(discord_user.id),
                "username": user,
                "balance": default_balance
            })
            print("Created Bank Account for", discord_user)
            save_bank()
            return True, data
        else:
            return False, data
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return False, {"message": str(error)}

def get_balance(user, number_only):
    print(f"Cecking ballance for {user}")
    try:
        response = requests.post(
            f"{API_BASE}/checkBalance",
            headers={"Content-Type": "application/json"},
            json={
                "username": user
            }
        )
        if response.status_code == 200:
            data = response.json()
            print("Status:", response.status_code)
            print("Response:", data)
            if data.get("success") is True and number_only is False:
                return f"The balance for the {user} is {data['balance']}"
            elif data.get("success") is True and number_only is True:
                return data["balance"]
            else:
                return data.get("message", "Unknown error")
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return str(error)

def get_leaderboard(guild):
    leaderboard = []
    for entry in discord_user_created_bank:
        username = entry.get("username")
        discord_id = entry.get("discord_id")
        balance = entry.get("balance", 0)  # use stored balance, default to 0 if missing
        leaderboard.append((discord_id, username, balance))

    # Sort by balance (descending) and return top 10
    leaderboard.sort(key=lambda x: x[2], reverse=True)
    return leaderboard[:10]

def refresh_balances():
    global discord_user_created_bank
    for entry in discord_user_created_bank:
        username = entry["username"]
        try:
            response = requests.post(
                f"{API_BASE}/checkBalance",
                headers={"Content-Type": "application/json"},
                json={"username": username}
            )
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    entry["balance"] = data["balance"]
        except requests.exceptions.RequestException as error:
            print(f"Error refreshing balance for {username}: {error}")
    save_bank()
    print("✅ Refreshed all balances from API")

def autenticate(username:str, password:str):
    try:
        response = requests.post(
            f"{API_BASE}/authenticateUser",
            headers={"Content-Type": "application/json"},
            json={"username": username, "password": password}
        )
        data = response.json()
        if data.get("success"):
            print(f"Authentication successful {username}")
            return True
        else:
            print(f"Authentication failed {username}")
            print(response.json())
            return False
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return False

def claim_user(discord_id, username, password):
    global discord_user_created_bank
    if autenticate(username, password) is True:
        discord_user_created_bank.append({
            "discord_id": str(discord_id),
            "username": username,
            "balance": default_balance
        })
        save_bank()
        return True
    else:
        return False

#discord

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.messages = True
intents.members = True
intents.message_content = True
intents.dm_messages = True

bot = commands.Bot(command_prefix='!', intents=intents)


@tasks.loop(hours=1)
async def auto_refresh():
    refresh_balances()

@bot.event
async def on_ready():
    print(f"We are redy to go as in, {bot.user.name}")
    auto_refresh.start()

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.name}")

@bot.command()
async def create(ctx, bank_user: str, pw: str):
    await ctx.send(f"creating bank account with {bank_user}")
    success, data = create_bank_account(bank_user, pw, ctx.author, False)
    if success:
        await ctx.send(f"✅ {data['message']}")
    else:
        await ctx.send(f"❌ {data['message']}")

@bot.command()
async def balance(ctx, *, bank_user: str):
    result = get_balance(bank_user, False)
    await ctx.send(f"{result}")

@bot.command()
async def leaderboard(ctx):
    if not discord_user_created_bank:
        await ctx.send("❌ No users found in the leaderboard.")
        return
    # Sort by cached balance
    leaderboard = sorted(
        discord_user_created_bank,
        key=lambda x: x["balance"],
        reverse=True
    )[:10]
    message_lines = ["**🏆 Top 10 Leaderboard 🏆**\n"]
    for i, entry in enumerate(leaderboard, start=1):
        username = entry.get("username", "Unknown User")
        balance = entry.get("balance", 0)
        message_lines.append(f"**{i}.** {username} → 💰 {balance}")
    await ctx.send("\n".join(message_lines))

@bot.command()
@commands.has_permissions(administrator=True)  # only admins can run it
async def refresh(ctx):
    await ctx.send("🔄 Refreshing all balances from the API...")
    refresh_balances()
    await ctx.send("✅ Balances updated!")

@bot.command()
async def claim(ctx, bank_user: str, pw: str):
    await ctx.send(f"Claiming {bank_user}")
    if claim_user(ctx.author.id,bank_user, pw) is False:
        await ctx.send(f"Failed to claim {bank_user}")
    else:
        await ctx.send(f"Successfully claimed {bank_user}")

#print("TOKEN:", TOKEN)


load_bank()
bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)