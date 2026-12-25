
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
import random
import asyncio
import os

load_dotenv()

bot = commands.Bot(
    command_prefix="!",
    intents=discord.Intents.default()
)

bot.allowed_mentions = discord.AllowedMentions.none()

COLOR = 0x9333EA


# EMBED DESIGN

def make_embed(title, description):
    embed = discord.Embed(
        title=title,
        description=description,
        color=COLOR
    )
    embed.set_footer(text="Trickster | Entertainment")
    return embed


# STARTUP

@bot.event
async def on_ready():
    await bot.change_presence(
        activity=discord.Game(
            name="Mind Games | /help"
        )
    )
    print(f"Logged in as {bot.user}")
    print("Trickster is online!")


@bot.event
async def setup_hook():
    await bot.tree.sync()


# PING

@bot.tree.command(
    name="ping",
    description="Check bot latency"
)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=make_embed(
            "Bot Status",
            f"Latency: {round(bot.latency * 1000)}ms"
        ),
        ephemeral=True
    )


# ROAST

@bot.tree.command(
    name="roastme",
    description="Get a playful roast"
)
@app_commands.checks.cooldown(1, 10.0)
async def roastme(interaction: discord.Interaction):
    roasts = [
        "Your gaming strategy is sponsored by the respawn button.",
        "Your reaction time is like a Windows update.",
        "Even your calculator needs a calculator.",
        "Your Wi-Fi has more plot twists than a movie.",
        "You would lose a staring contest with a loading screen."
    ]

    await interaction.response.send_message(
        embed=make_embed(
            "Trickster Roast",
            random.choice(roasts)
        ),
        ephemeral=True
    )


# FAKE HACK SIMULATION

@bot.tree.command(
    name="fakehack",
    description="Run a fictional hacking simulation"
)
@app_commands.checks.cooldown(1, 20.0)
async def fakehack(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=make_embed(
            "Fictional Simulation",
            "Starting imaginary scan..."
        ),
        ephemeral=True
    )

    stages = [
        "[##--------] 20% - Loading imaginary files",
        "[####------] 40% - Decoding fictional data",
        "[######----] 60% - Finding imaginary memes",
        "[########--] 80% - Processing nonsense",
        "[##########] 100% - Simulation complete"
    ]

    for stage in stages:
        await asyncio.sleep(1.5)

        await interaction.edit_original_response(
            embed=make_embed(
                "Fictional Simulation",
                f"```{stage}```"
            )
        )

    await asyncio.sleep(1)

    await interaction.edit_original_response(
        embed=make_embed(
            "Simulation Complete",
            "No real data was accessed. This was a joke."
        )
    )


# MAGIC 8 BALL

@bot.tree.command(
    name="8ball",
    description="Ask the magic 8-ball"
)
@app_commands.checks.cooldown(1, 5.0)
async def eightball(
    interaction: discord.Interaction,
    question: str
):
    answers = [
        "Definitely.",
        "Absolutely not.",
        "Probably.",
        "Very unlikely.",
        "Ask again later.",
        "The future is unclear.",
        "Without a doubt.",
        "My sources say no."
    ]

    await interaction.response.send_message(
        embed=make_embed(
            "Magic 8-Ball",
            f"Question: {question[:500]}\n\n"
            f"Answer: {random.choice(answers)}"
        ),
        ephemeral=True
    )


# SUS RATING

@bot.tree.command(
    name="sus",
    description="Check your suspicion rating"
)
@app_commands.checks.cooldown(1, 5.0)
async def sus(interaction: discord.Interaction):
    rating = random.randint(0, 100)

    await interaction.response.send_message(
        embed=make_embed(
            "Suspicion Scanner",
            f"Your fictional suspicion rating is {rating}%."
        ),
        ephemeral=True
    )


# COIN FLIP

@bot.tree.command(
    name="coinflip",
    description="Flip a coin"
)
@app_commands.checks.cooldown(1, 5.0)
async def coinflip(interaction: discord.Interaction):
    result = random.choice(["Heads", "Tails"])

    await interaction.response.send_message(
        embed=make_embed("Coin Flip", result),
        ephemeral=True
    )


# REVERSE TEXT

@bot.tree.command(
    name="reverse",
    description="Reverse your text"
)
@app_commands.checks.cooldown(1, 5.0)
async def reverse(
    interaction: discord.Interaction,
    text: str
):
    await interaction.response.send_message(
        embed=make_embed(
            "Reversed Text",
            text[:500][::-1]
        ),
        ephemeral=True
    )


# RANDOM JOKES

@bot.tree.command(
    name="joke",
    description="Get a random joke"
)
@app_commands.checks.cooldown(1, 5.0)
async def joke(interaction: discord.Interaction):
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why was the computer cold? It left its Windows open.",
        "Why did the developer go broke? He ran out of cache.",
        "Why did the computer go to the doctor? It had a virus.",
        "Why was the keyboard tired? It worked two shifts."
    ]

    await interaction.response.send_message(
        embed=make_embed(
            "Trickster Jokes",
            random.choice(jokes)
        ),
        ephemeral=True
    )


# RICKROLL

@bot.tree.command(
    name="rickroll",
    description="Get the classic Rickroll video"
)
@app_commands.checks.cooldown(1, 10.0)
async def rickroll(interaction: discord.Interaction):
    await interaction.response.send_message(
        embed=make_embed(
            "Classic Rickroll",
            "[Watch the video](https://www.youtube.com/watch?v=dQw4w9WgXcQ)"
        ),
        ephemeral=True
    )


# HELP MENU

@bot.tree.command(
    name="help",
    description="View Trickster commands"
)
async def help_command(interaction: discord.Interaction):
    embed = make_embed(
        "Trickster | Command Menu",
        "A little chaos. A lot of mischief."
    )

    command_list = {
        "/ping": "Check bot latency",
        "/roastme": "Get a playful roast",
        "/fakehack": "Run a fictional simulation",
        "/8ball": "Ask the magic 8-ball",
        "/sus": "Check your suspicion rating",
        "/coinflip": "Flip a coin",
        "/reverse": "Reverse your text",
        "/joke": "Get a random joke",
        "/rickroll": "Get the classic Rickroll",
        "/help": "Display this menu"
    }

    for name, description in command_list.items():
        embed.add_field(
            name=name,
            value=description,
            inline=False
        )

    await interaction.response.send_message(
        embed=embed,
        ephemeral=True
    )


# ERROR HANDLER

@bot.tree.error
async def on_command_error(interaction, error):
    if isinstance(error, app_commands.CommandOnCooldown):
        message = (
            f"Please wait {error.retry_after:.1f} seconds."
        )
    else:
        message = "Something went wrong."
        print(error)

    if interaction.response.is_done():
        await interaction.followup.send(
            message,
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            message,
            ephemeral=True
        )


# START BOT

token = os.getenv("DISCORD_TOKEN")

if not token:
    print("Missing Discord bot token in .env")
else:
    bot.run(token)
