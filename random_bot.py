import discord
import random

# メッセージ内容を読むための設定
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'ログインしました: {client.user}')

@client.event
async def on_message(message):
    # Bot自身の発言は無視
    if message.author.bot:
        return

    # !rand と打たれたら乱数を返す
    if message.content == "!rand":
        number = random.randint(1, 100)
        await message.channel.send(f"🎲 あなたの乱数は【{number}】です")

# ↓ ここにBotトークンを貼る
client.run("MTQ1MDM2OTc4Nzk1ODkxOTE4OQ.GyOBmm.ZpFxxK6rKW4vncokSIGof1XyBfrxIrBgCmXfAU")
