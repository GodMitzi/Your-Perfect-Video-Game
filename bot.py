"""
Discord Game Quiz Bot - Recommends free-to-play games based on a 15-question quiz.
Uses FreeToGame API (no signup or API key required) and runs 24/7 on Railway/Render.
"""

import os
import discord
from discord import app_commands
from discord.ui import Button, View
from dotenv import load_dotenv

from quiz_data import QUIZ_QUESTIONS
from freetogame_client import FreeToGameClient
from matcher import process_quiz_answers

load_dotenv()

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Store quiz state per user
quiz_state: dict[int, dict] = {}
game_client: FreeToGameClient | None = None


class QuizView(View):
    """View with 4 buttons for multiple choice answers."""

    def __init__(self, question_idx: int, user_id: int, timeout: float = 300.0):
        super().__init__(timeout=timeout)
        self.question_idx = question_idx
        self.user_id = user_id
        q = QUIZ_QUESTIONS[question_idx]
        for i, opt in enumerate(q["options"]):
            btn = Button(
                label=opt["text"][:80],
                style=discord.ButtonStyle.primary if i == 0 else discord.ButtonStyle.secondary,
                custom_id=f"quiz_{user_id}_{question_idx}_{i}",
            )
            btn.callback = self.make_callback(i)
            self.add_item(btn)

    def make_callback(self, opt_idx: int):
        async def callback(interaction: discord.Interaction):
            if interaction.user.id != self.user_id:
                await interaction.response.send_message(
                    "This quiz is for someone else! Use `/gamequiz` to start your own.",
                    ephemeral=True,
                )
                return
            state = quiz_state.get(self.user_id)
            if not state or state.get("current_q") != self.question_idx:
                await interaction.response.send_message(
                    "This quiz has expired or was already completed. Use `/gamequiz` to start again.",
                    ephemeral=True,
                )
                return
            state["answers"].append((self.question_idx, opt_idx))
            state["current_q"] = self.question_idx + 1
            await interaction.response.defer()

            if state["current_q"] >= len(QUIZ_QUESTIONS):
                await finish_quiz(interaction, self.user_id)
                if self.user_id in quiz_state:
                    del quiz_state[self.user_id]
            else:
                current = state["current_q"]
                q = QUIZ_QUESTIONS[current]
                progress = f"**Question {current + 1} of {len(QUIZ_QUESTIONS)}**"
                text = f"{progress}\n\n{q['text']}"
                view = QuizView(current, self.user_id)
                await interaction.followup.send(content=text, view=view, ephemeral=False)

        return callback


async def finish_quiz(interaction: discord.Interaction, user_id: int):
    """Run matching algorithm and post the game recommendation embed."""
    state = quiz_state.get(user_id)
    if not state or not game_client:
        await interaction.followup.send(
            "Something went wrong. Please try `/gamequiz` again.",
            ephemeral=True,
        )
        return

    api_params, match_reasons = process_quiz_answers(state["answers"])
    category = api_params.get("category", "")
    platform = api_params.get("platform", "all")
    tags = api_params.get("tags", [])

    game = await game_client.find_best_match(
        category=category,
        platform=platform,
        tags=tags,
    )

    if not game:
        await interaction.followup.send(
            "Couldn't find a matching game right now. Try again in a minute!",
            ephemeral=True,
        )
        return

    # FreeToGame list items have short_description; fetch full details for longer description
    details = await game_client.get_game_details(game["id"])
    game_data = details if details else game

    desc = game_data.get("short_description") or game_data.get("description") or ""
    if desc and len(desc) > 400:
        desc = desc[:400] + "..."

    store_link = game_data.get("game_url") or game_data.get("freetogame_profile_url") or "https://www.freetogame.com"
    store_name = "FreeToGame"

    why_matched = "\n".join(f"• {r}" for r in match_reasons) if match_reasons else "• Based on your quiz answers!"

    embed = discord.Embed(
        title=f"🎮 Your Game Match: {game_data.get('title', game.get('title', 'Unknown'))}",
        description=desc,
        color=0x5865F2,
        url=store_link,
    )
    embed.set_thumbnail(url=game_data.get("thumbnail", game.get("thumbnail", "")))
    embed.add_field(name="📂 Genre", value=game_data.get("genre", game.get("genre", "N/A")), inline=True)
    embed.add_field(name="📅 Released", value=game_data.get("release_date", game.get("release_date", "N/A")), inline=True)
    embed.add_field(name="🔗 Get it here (FREE)", value=f"[{store_name}]({store_link})", inline=False)
    embed.add_field(name="Why this game?", value=why_matched, inline=False)
    embed.set_footer(text="Data from FreeToGame.com • All games are free to play! Take the quiz again for different results.")

    await interaction.followup.send(embed=embed, ephemeral=False)


@tree.command(name="gamequiz", description="Take a 15-question quiz to get a personalized free game recommendation!")
async def gamequiz(interaction: discord.Interaction):
    """Start the game recommendation quiz."""
    user_id = interaction.user.id
    if user_id in quiz_state:
        await interaction.response.send_message(
            "You already have a quiz in progress! Complete it or wait for it to expire.",
            ephemeral=True,
        )
        return

    quiz_state[user_id] = {"answers": [], "current_q": 0}
    await interaction.response.send_message(
        "**🎮 Game Quiz** - Answer 15 questions to get a personalized free game recommendation!\n"
        "Click a button to choose your answer for each question.\n\n"
        "Starting in 2 seconds...",
        ephemeral=False,
    )

    import asyncio
    await asyncio.sleep(2)

    state = quiz_state.get(user_id)
    if not state:
        return

    q = QUIZ_QUESTIONS[0]
    text = f"**Question 1 of {len(QUIZ_QUESTIONS)}**\n\n{q['text']}"
    view = QuizView(0, user_id)

    await interaction.followup.send(content=text, view=view, ephemeral=False)


@client.event
async def on_interaction(interaction: discord.Interaction):
    """Handle button clicks for quiz answers."""
    if not interaction.data or "custom_id" not in interaction.data:
        await tree.process_command(interaction)
        return

    cid = interaction.data["custom_id"]
    if not cid.startswith("quiz_"):
        await tree.process_command(interaction)
        return

    parts = cid.split("_")
    if len(parts) != 4:
        await tree.process_command(interaction)
        return

    try:
        owner_id = int(parts[1])
        q_idx = int(parts[2])
        opt_idx = int(parts[3])
    except ValueError:
        await tree.process_command(interaction)
        return

    if interaction.user.id != owner_id:
        await interaction.response.send_message(
            "This quiz belongs to someone else. Use `/gamequiz` to start your own!",
            ephemeral=True,
        )
        return

    state = quiz_state.get(owner_id)
    if not state:
        await interaction.response.send_message(
            "This quiz has expired. Use `/gamequiz` to start a new one!",
            ephemeral=True,
        )
        return

    state["answers"].append((q_idx, opt_idx))
    state["current_q"] = q_idx + 1

    await interaction.response.defer()

    if state["current_q"] >= len(QUIZ_QUESTIONS):
        await finish_quiz(interaction, owner_id)
        if owner_id in quiz_state:
            del quiz_state[owner_id]
    else:
        current = state["current_q"]
        q = QUIZ_QUESTIONS[current]
        progress = f"**Question {current + 1} of {len(QUIZ_QUESTIONS)}**"
        text = f"{progress}\n\n{q['text']}"
        view = QuizView(current, owner_id)
        await interaction.followup.send(content=text, view=view, ephemeral=False)


@client.event
async def on_ready():
    global game_client
    game_client = FreeToGameClient()
    await tree.sync()
    print(f"Logged in as {client.user} (ID: {client.user.id})")
    print("Use /gamequiz to start the quiz! (FreeToGame API - no key required)")


def main():
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        print("ERROR: DISCORD_BOT_TOKEN is not set in environment!")
        print("Create a .env file with DISCORD_BOT_TOKEN=your_token")
        return
    client.run(token)


if __name__ == "__main__":
    main()
