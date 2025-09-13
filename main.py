import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import json
import requests
from sympy import false

load_dotenv()

#env variabiles
BANK_FILE = os.getenv('BANK_FILE')
SUNBANK_KEY = os.getenv('SUNBANK_KEY')
TOKEN = os.getenv('DISCORD_TOKEN')
API_BASE = os.getenv('API_BASE')



balance = 100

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
def create_bank_account(user, pw, discord_user):
    status = False
    print(f"Creating Bank Account for {user}")
    for x in discord_user_created_bank:
        if x == str(discord_user.id):  # store by ID, not object
            print(f"Bank Account already exists for {discord_user}")
            return False
    try:
        response = requests.post(
            f"{API_BASE}/createUser",
            headers={"Content-Type": "application/json"},
            json={
                "username": user,
                "password": pw,
                "initialBalance": balance,
                "apiKey": SUNBANK_KEY
            }
        )

        # Parse JSON response
        data = response.json()
        print("Status:", response.status_code)
        print("Response:", data)
        if data["success"] == False:
            status = False
        if data["success"] == True:
            status = True
    except requests.exceptions.RequestException as error:
            print("Error:", error)
    if status==True:
        discord_user_created_bank.append(str(discord_user.id))
        save_bank()  # save after change
    print(status)
    return status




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
    if create_bank_account(bank_user, pw, ctx.author)==True:
        await ctx.send(f"Bank account created for {bank_user} with {pw} password")
    else:
        await ctx.send("Bank account creation failed try changing username or try making the password at least 6 characters long (or if it dosn't work contact administerator)")


#print("TOKEN:", TOKEN)


load_bank()
bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)