import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

#creating the bank account
def create_bank_account(user):
    print(f"Creating Bank Account for {user}")
    return True


load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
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

@bot.event
async def on_member_join(member):
    await member.send(f"Hello, {member.name}")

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
async def create(ctx, *, bank_user):
    await ctx.send(f"creating bank account with {bank_user}")
    if create_bank_account(bank_user):
        await ctx.send(f"Bank account created for {bank_user}")
    else:
        await ctx.send("Bank account creation failed")


#print("TOKEN:", TOKEN)

bot.run(TOKEN, log_handler=handler, log_level=logging.DEBUG)