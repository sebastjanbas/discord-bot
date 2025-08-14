from pathlib import Path

import discord
from discord import ActivityType
from discord import activity
from discord.ext import commands, tasks
from random import choice
import time


class MusicBot(commands.Bot):
    def __init__(self):
        self._cogs = [p.stem for p in Path(".").glob("./bot/cogs/*.py")]
        super().__init__(
            command_prefix=self.prefix,
            case_insensitive=True,
            intents=discord.Intents.all(),
        )

    def setup(self):
        print("Running setup...")

        for cog in self._cogs:
            self.load_extension(f"bot.cogs.{cog}")
            print(f" Loaded `{cog}` cog.")

        print("Setup complete.")

    def run(self):
        self.setup()

        with open("data/token.0", "r", encoding="utf-8") as f:
            TOKEN = f.read()

        print("Running bot...")
        super().run(TOKEN, reconnect=True)

    async def shutdown(self):
        print("Closing connection to Discord...")
        await super().close()

    async def close(self):
        print("Closing on keyboard interrupt...")
        await self.shutdown()

    async def on_connect(self):
        print(f" Connected to Discord (latency: {self.latency*1000:,.0f} ms).")

    async def on_resumed(self):
        print("Bot resumed.")

    async def on_disconnect(self):
        print("Bot disconnected.")

    async def on_error(self, err, *args, **kwargs):
        raise

    async def on_command_error(self, ctx, exc):
        raise getattr(exc, "original", exc)



    async def on_ready(self):
        self.client_id = (await self.application_info()).id
        print("Bot ready.")

        await commands.Bot.change_presence(self, activity=discord.Activity(type=ActivityType.watching, name='Watching Your Mum Get Undressed'))
        
        # await commands.Bot.change_presence(self, activity=discord.Activity(type=ActivityType.listening, name='Never Gonna Give You Up', url = 'https://www.youtube.com/watch?v=o-YBDTqX_ZU'))
        
        # await commands.Bot.change_presence(self, activity=discord.Game("I Don't Have Birthdays. I Level Up."))
        
        # await commands.Bot.change_presence(self, activity=discord.Streaming(name='League Of Legends', url='https://www.twitch.tv/directory/game/League%20of%20Legends'))

            
        

    async def prefix(self, bot, msg):
        return commands.when_mentioned_or("-")(bot, msg)

    async def process_commands(self, msg):
        ctx = await self.get_context(msg, cls=commands.Context)

        if ctx.command is not None:
            await self.invoke(ctx)

    async def on_message(self, msg):
        if not msg.author.bot:
            await self.process_commands(msg)
