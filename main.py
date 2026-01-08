import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv('DISCORD_TOKEN')
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode= 'w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix='#', intents=intents)
role1= "descendent of Aurora"

@bot.event
async def on_ready():
    print(f" We're ready to get in {bot.user.name}")


@bot.event
async def on_member_join(member):

    WELCOME_CHANNEL_ID = 1294200274952654923

    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel:
        await channel.send(
            f"Bonjour or Bonsoir (if you graced us with your presence in the mystical twilight) C'mon get in {member.mention} 😎 also a redpacket for you🧧 hehe Enjoy lah!")
    else:
        print(f"❌ Could not find channel with ID {WELCOME_CHANNEL_ID}")
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "fuck" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention} Only those who cannot express themselves intelligently would resort to such crude substitutions in vocabulary ")
    await bot.process_commands(message)
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")
@bot.command()
async def assign(ctx):
    role= discord.utils.get(ctx.guild.roles, name="descendent of Aurora")
    if role:
        await  ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {role1}")
    else:
        await ctx.send("Role doesnt exist")
@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name="descendent of Aurora")
    if role:
        await  ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} has had the honour of {role1} but now removed")
    else:
        await ctx.send("Role doesnt exist")
@bot.command()
async def dm(ctx, *, msg):
    await ctx.author.send(f"You said {msg}")

@bot.command()
async def reply(ctx):
    await ctx.reply("This is a reply to your message!")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="New Poll", description=question)
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("👍")
    await poll_message.add_reaction("👎")


bot.run(token, log_handler=handler, log_level=logging.DEBUG)




