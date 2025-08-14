from discord import guild
from wavelink.websocket import WebSocket
from bot.bot import MusicBot
import discord
import random
from discord.ext import commands
from random import choice, randint


# Comment Code Block Ctrl+K+C/Ctrl+K+U

class Entertainment(commands.Cog, commands.Bot):
    def __init__(self, bot):
        self.bot = bot

    # @commands.command(name='ping', help='Displays the current ping')
    # async def ping_command(self, ctx):
    #     await ctx.send(f'Latency: {commands.Bot.latency*1000:,.0f} ms.')
    
    
    @commands.command(name='serverinfo', aliases=['sinfo'])
    async def serverinfo_command(self, ctx):
        
        name = str(ctx.guild.name)
        description = str(ctx.guild.description)

        owner = str(ctx.guild.owner)
        id = str(ctx.guild.id)
        region = str(ctx.guild.region)
        memberCount = str(ctx.guild.member_count)

        icon = str(ctx.guild.icon_url)
        
        embed = discord.Embed(
            title=name + " Server Information",
            description=description,
            color=discord.Color.blue()
            )
        embed.set_thumbnail(url=icon)
        embed.add_field(name="Owner", value=owner, inline=True)
        embed.add_field(name="Server ID", value=id, inline=True)
        embed.add_field(name="Region", value=region, inline=True)
        embed.add_field(name="Member Count", value=memberCount, inline=True)

        await ctx.send(embed=embed)


    @commands.command(name='hello',aliases=['h'], help='Say hello!')
    async def hello_command(self, ctx):
        responses = [
            '***grumble** Why did you wake me up?*',
            '*Top of the morning to you lad!*',
            '*Pa kwa je s tabo model*',
            '*Nea se zajebavaj čuj!*'
        ]
        await ctx.send(choice(responses))

    @commands.command(name='credits',help='Credits and special mentions')
    async def credits_command(self, ctx):
        await ctx.send(
            '***Made by `GeneralSeba aka SebaŽurer MrOdlično`***\n'
            +'*Special mentions goes to `RK Coding` and `Carberra`*'
        )
    
    @commands.command(name='dm', help='Kolk gay si?')
    async def dm_command(self, ctx):

        procent = randint(0,100)

        await ctx.author.send(
            f'*You are {procent}% gay*\n'
            +'*XD*'        
        )
    @commands.command(name='propaganda', aliases=['prop'],help='OLI ZA PREDSEDNIKA!!')
    async def propaganda_command(self, ctx):
        await ctx.send('<:Vote:888415540719263844> ***__OLI ZA PREDSEDNIKA__*** <:Vote:888415540719263844>')
        await ctx.send(file=discord.File('OlekZaPredsednika.jpg'))
        await ctx.send('<:dogruski:888493209737650207> *Glasuj zdaj!* <:Cool_Finger_Guns:780771160966168587>')

    @commands.command(name='joke', aliases=['haha'], help='Wanna hear a joke? Let the bot say one')
    async def joke_command(self, ctx):
        jokes = [
            "*I'm afraid for the calendar. Its days are numbered.*",
            "*My wife said I should do lunges to stay in shape. That would be a big step forward.*",
            "*Why do fathers take an extra pair of socks when they go golfing?" "In case they get a hole in one!*",
            "*Singing in the shower is fun until you get soap in your mouth. Then it's a soap opera.*",
            "*What do a tick and the Eiffel Tower have in common?" "They're both Paris sites.*",
            "*What do you call a fish wearing a bowtie?" "Sofishticated.*",
            "*How do you follow Will Smith in the snow?" "You follow the fresh prints.*",
            '*If April showers bring May flowers, what do May flowers bring? "Pilgrims."*',
            "*I thought the dryer was shrinking my clothes. Turns out it was the refrigerator all along.*",
            '*What do you call a factory that makes okay products? "A satisfactory."*',
            "*Dear Math, grow up and solve your own problems.*",
            '*What did the janitor say when he jumped out of the closet? "Supplies!"*',
            "*Have you heard about the chocolate record player? It sounds pretty sweet.*",
            '*What did the ocean say to the beach? "Nothing, it just waved."*',
            "*Why do seagulls fly over the ocean? Because if they flew over the bay, we'd call them bagels.*",
            "*I only know 25 letters of the alphabet. I don't know y.*",
            '*How does the moon cut his hair? "Eclipse it."*',
            "*I used to be addicted to soap, but I'm clean now.*",
            "*A guy walks into a bar...and he was disqualified from the limbo contest.*",
            "*You think swimming with sharks is expensive? Swimming with sharks cost me an arm and a leg.*",
            "*When two vegans get in an argument, is it still called a beef?*",
            "*I ordered a chicken and an egg from Amazon. I'll let you know...*",
            "*Do you wanna box for your leftovers?" "No, but I'll wrestle you for them.*",
            "*That car looks nice but the muffler seems exhausted.*",
            "*Shout out to my fingers. I can count on all of them.*",
            "*If a child refuses to nap, are they guilty of resisting a rest?*",
            "*What country's capital is growing the fastest? Ireland. Every day it's Dublin.*",
            "*I once had a dream I was floating in an ocean of orange soda. It was more of a fanta sea.*",
            "*Did you know corduroy pillows are in style? They're making headlines.*",
            "*Did you hear about the kidnapping at school? It's okay, he woke up.*",
            '*A cheeseburger walks into a bar. The bartender says, "Sorry, we don not serve food here."*'


        ]
        await ctx.send('<a:yelol:888493039696355328> ' + choice(jokes))

    
    @commands.command(name='rockpaperscissors',aliases=['rps'], help='Play the game of rock, paper, scissors.')
    async def rps_command(self, ctx):
        
        rock = discord.File('rock.jpg')
        paper = discord.File('paper.jpg')
        scissors = discord.File('scissors.jpg')

        game = [rock, paper, scissors]

        await ctx.send('*I choose this! What about you.*')
        await ctx.send(file= choice(game))

    



def setup(bot):
    bot.add_cog(Entertainment(bot))