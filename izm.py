import discord
from discord.ext import commands
import random
import asyncio
import datetime
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# ----------------------
# BOT HAZIR
# ----------------------
@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")
    await bot.change_presence(activity=discord.Game("!yardım"))

# ----------------------
# YARDIM MENÜ
# ----------------------
@bot.command()
async def yardım(ctx):
    embed = discord.Embed(
        title="📜 Komutlar",
        color=discord.Color.blue()
    )
    embed.add_field(name="🎮 Eğlence", value="!zar\n!yazitura\n!8ball", inline=False)
    embed.add_field(name="🛠 Moderasyon", value="!temizle\n!kick\n!ban", inline=False)
    embed.add_field(name="⚙ Utility", value="!ping\n!sunucu\n!kullanıcı", inline=False)
    await ctx.send(embed=embed)

# ----------------------
# PING
# ----------------------
@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 Ping: {round(bot.latency * 1000)}ms")

# ----------------------
# ZAR
# ----------------------
@bot.command()
async def zar(ctx):
    await ctx.send(f"🎲 Zar: {random.randint(1,6)}")

# ----------------------
# YAZI TURA
# ----------------------
@bot.command()
async def yazitura(ctx):
    await ctx.send(random.choice(["🪙 Yazı", "🪙 Tura"]))

# ----------------------
# 8BALL
# ----------------------
@bot.command()
async def ball(ctx, *, soru):
    cevaplar = [
        "Evet",
        "Hayır",
        "Kesinlikle",
        "Sanmıyorum",
        "Büyük ihtimalle",
        "Tekrar sor"
    ]
    await ctx.send(f"🎱 {random.choice(cevaplar)}")

# ----------------------
# MESAJ TEMİZLE
# ----------------------
@bot.command()
@commands.has_permissions(manage_messages=True)
async def temizle(ctx, miktar: int):
    await ctx.channel.purge(limit=miktar+1)
    await ctx.send(f"🧹 {miktar} mesaj silindi.", delete_after=3)

# ----------------------
# KICK
# ----------------------
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, sebep="Sebep yok"):
    await member.kick(reason=sebep)
    await ctx.send(f"👢 {member} atıldı.")

# ----------------------
# BAN
# ----------------------
@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, sebep="Sebep yok"):
    await member.ban(reason=sebep)
    await ctx.send(f"🔨 {member} banlandı.")

# ----------------------
# SUNUCU BİLGİ
# ----------------------
@bot.command()
async def sunucu(ctx):
    guild = ctx.guild
    embed = discord.Embed(title=guild.name, color=discord.Color.green())
    embed.add_field(name="Üye Sayısı", value=guild.member_count)
    embed.add_field(name="Kuruluş", value=guild.created_at.strftime("%d/%m/%Y"))
    await ctx.send(embed=embed)

# ----------------------
# KULLANICI BİLGİ
# ----------------------
@bot.command()
async def kullanıcı(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=member.name, color=discord.Color.purple())
    embed.add_field(name="ID", value=member.id)
    embed.add_field(name="Hesap Oluşturma", value=member.created_at.strftime("%d/%m/%Y"))
    embed.set_thumbnail(url=member.avatar.url if member.avatar else None)
    await ctx.send(embed=embed)
bot.run(TOKEN)
bot.run(TOKEN)
