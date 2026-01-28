import os
import discord
from discord.ext import commands
from unidecode import unidecode

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

def urdu_to_roman(text):
    return unidecode(text)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if any("\u0600" <= c <= "\u06FF" for c in message.content):
        roman = urdu_to_roman(message.content)
        await message.reply(f"Roman Urdu:\n{roman}")

    await bot.process_commands(message)

bot.run(TOKEN)
