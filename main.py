import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os


load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.messages = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"We are redy to ga as in, {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.send(f"Hello, {member.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if "caca" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} -do not use bad words!")

    await bot.process_commands(message)#do not remove


#print("TOKEN:", TOKEN)

bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)