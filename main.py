import discord
from discord.ext import commands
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
def create_bank_account(user, pw, discord_user, overide):
    print(f"Creating Bank Account for {user}")
    if overide == False:
        for x in discord_user_created_bank:
            if x == str(discord_user.id):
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
            discord_user_created_bank.append(str(discord_user.id))
            print("Created Bank Account for", discord_user)
            save_bank()
            return True, data
        else:
            return False, data
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return False, {"message": str(error)}

def get_balance(user):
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
            if data.get("success") is True:
                return f"The balance for the {user} is {data['balance']}"
            else:
                return data.get("message", "Unknown error")
    except requests.exceptions.RequestException as error:
        print("Error:", error)
        return str(error)


#discord

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.messages = True
intents.members = True
intents.message_content = True
intents.dm_messages = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"We are redy to go as in, {bot.user.name}")

#@bot.event
#async def on_member_join(member):
#    await member.send(f"Hello, {member.name}")

#@bot.event
#async def on_message(message):
#    print(message.content)
#    if message.author == bot.user:
#        return
#    if "caca" in message.content.lower():
#        print("caca")
#        await message.delete()
#        await message.channel.send(f"{message.author.mention} -do not use bad words!")
    #if "!hello" in message.content.lower():
    #    await message.delete()
    #if "!create" in message.content.lower():
    #    await message.delete()
#    await bot.process_commands(message)  # do not remove

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.name}")

#@bot.command()
#async def assing(ctx):
#    role = discord.utils.get(ctx.guild.roles, name="comunity member")
#    if role:
#        await ctx.author.add_roles(role)
#        await ctx.send(f"{ctx.author.mention} You are now a comunity member!")
#    else:
#        await ctx.send("role dosn't exist")

#@bot.command()
#async def remove(ctx):
#    role = discord.utils.get(ctx.guild.roles, name="comunity member")
#    if role:
#        await ctx.author.remove_roles(role)
#        await ctx.send(f"{ctx.author.mention} You are no longer a comunity member!")
#    else:
#        await ctx.send("role dosn't exist")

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
    result = get_balance(bank_user)
    await ctx.send(f"{result}")

#print("TOKEN:", TOKEN)


load_bank()
bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)