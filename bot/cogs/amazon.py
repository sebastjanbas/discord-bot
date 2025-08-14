from discord import guild
from wavelink.websocket import WebSocket
from discord.ext.commands.errors import MissingRequiredArgument
from bot.bot import MusicBot
import discord
import random
from discord.ext import commands
from random import choice, randint
from os import write
import csv
from selenium import webdriver
from bs4 import BeautifulSoup
import asyncio

class IndexOutOfRange(commands.CommandError):
    pass

class AmazonScraper(commands.Cog, commands.Bot):

    def __init__(self, bot):
        self.bot = bot

    async def generate_url(self, search_term, page, cuntry):
        base_template = 'https://www.amazon.'+cuntry+'/s?k={}&ref=nb_sb_noss_1'
        search_term = search_term.replace(' ', '+')
        stem = base_template.format(search_term)
        url_template = stem + '&page={}'
        if page == 1:
            return stem
        else:
            return url_template.format(page)

    async def get_url(self,search_term, cuntry):
        """ Generate a url from search term """
        template = "https://www.amazon."+cuntry+"/s?k={}&ref=nb_sb_noss_1"
        search_term = search_term.replace(' ','+')
        # Add term quary to url
        url = template.format(search_term)
        # Add page quary placeholder 
        url += "$page={}"
        return url

    async def extract_record(self, item, cuntry):
        """ Extract and return data from a single record"""

        # Description and url
        atag = item.h2.a
        description = atag.text.strip()
        description = description.replace(',','|')
        url = "https://www.amazon."+cuntry+"/" + atag.get("href")

        try:
            # Price and reviews
            price_parent = item.find("span","a-price")
            #price = price_parent.find("span", "a-price-whole").text
            price = price_parent.find("span", "a-offscreen").text
        except AttributeError:
            return
        try:
            rating = item.i.text
            review_count = item.find("span", {"class":"a-size-base"}).text
        except AttributeError:
            rating = 'None'
            review_count = 'None'

        return description, price, rating, review_count, url        


    @commands.command(name='amazon', aliases=['find','az'],help='Search amazon for stuff | type -amazonhelp for more info')
    async def amazon_command(self,ctx, search_term, number_of_pages = 1, cuntry = 'com'):
        """ Run main program routine """

        search_term = search_term.replace('_', ' ')
        if number_of_pages > 20:
            raise IndexOutOfRange

        driver = webdriver.Chrome()
        records = []
        records_scraped = 0
        await ctx.send(f'*Searching `amazon.{cuntry}` for product name: `{search_term}`*')
        await ctx.send(f'*Searching `{number_of_pages}` page/s*')

        for page in range(1, number_of_pages+1):
            search_url = await self.generate_url(search_term, page, cuntry)
            print(search_url)
            driver.get(search_url)
            print('Waiting for page to load')
            soup = BeautifulSoup(driver.page_source,"html.parser")
            results = soup.find_all("div",{"data-component-type":"s-search-result"})
            

            for item in results:
                record = await self.extract_record(item, cuntry)
                if record:
                    records.append(record)
                
                records_scraped += 1
               

        driver.close()
        print(f'Scraped {records_scraped:,d} for the search term: {search_term}')
        await ctx.send(f'*Scraped `{records_scraped:,d}` for the search term: `{search_term}`*')
        

        with open('results.csv','w', newline="",encoding='utf-8')as f:
            header = ['Description','Price', 'Rating','ReviewCount', 'Url']
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(records)

        await ctx.send(file=discord.File('results.csv'))


    @amazon_command.error
    async def amazon_command_error(self, ctx, exc):
        if isinstance(exc, MissingRequiredArgument):
            await ctx.send('*No valid input*')
        elif isinstance(exc, IndexOutOfRange):
            await ctx.send('*Max number of pages is `20`*')

    @commands.command(name='amazonhelp', help='Desplays more information')
    async def amazonhelp_command(self, ctx):
        await ctx.send('`-amazon command have shortcuts like -az and -find`')
        await ctx.send('`example command: !find bonsai_tree 5 de`')
        await ctx.send('`bonsai_tree (name with underscore instead of space)`')
        await ctx.send('`5 (number of pages you want to search)`')
        await ctx.send('`de (where do you want to search your product`')
        await ctx.send('`de - Germany, co.uk - England and com - US)`')

def setup(bot):
    bot.add_cog(AmazonScraper(bot))