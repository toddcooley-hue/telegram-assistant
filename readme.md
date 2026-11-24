# Personal Field Assistant

I built this for the moment when a friend recommends a record, I have a thought about it on the walk home, and I want to remember both. I can send a message from my phone and find it later in Obsidian, where I already keep my notes.

The assistant is a Python bot that runs on my computer. Telegram is the front door. From the same chat, I can save an idea to my vault, keep a quick note in the bot, or ask an AI a question.

## What it looks like

With the bot running, send this in your private Telegram chat:

```text
/capture Listen to MO LÉAN by RÓIS again. Pay attention to where the voice starts to sound like part of the landscape.
```

Open your vault in Obsidian and look in **Telegram Inbox**. Your message is there as a Markdown note, ready to edit or link to another note.

| When you want to… | Send in Telegram |
| --- | --- |
| Save something to Obsidian | `/capture` followed by the text |
| Keep a quick note you can revisit in the chat | `/note` followed by the text |
| List your quick notes | `/notes` |
| Ask the AI a question | A regular message, such as “Give me three prompts for a listening journal.” |
| See the commands available in your version | `/help` |

## Set it up on Windows

You’ll need Python with the Windows `py` launcher, an Obsidian vault (the folder that holds your notes), a Telegram bot token from **@BotFather**, your numeric Telegram user ID, and an OpenAI API key.

### 1. Install the Python packages

Open the project folder in VS Code. Choose **Terminal → New Terminal** and run these commands in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install python-telegram-bot python-dotenv openai
```

If you already have a `.venv` folder for this project, start with the second command.

### 2. Connect your bot and vault

Create a file named `.env` in the same folder as `assistant.py`. Paste in the settings below, then replace the sample token, user ID, API key, and vault path with your own values.

```dotenv
TELEGRAM_BOT_TOKEN=your-telegram-bot-token
TELEGRAM_USER_ID=your-numeric-telegram-id
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-4.1-mini
OBSIDIAN_VAULT="C:/Users/YourName/Documents/YourVault"
```

### 3. Start the assistant and try it

```powershell
.\.venv\Scripts\python.exe assistant.py
```

Keep the terminal open. In Telegram, open your bot’s chat and send `/help`. Once it replies, try the capture example above. Press **Ctrl+C** in the terminal when you want to stop the bot. Next time, just run the start command again.

## Where your words go

Telegram delivers your messages to the bot on your computer. A `/capture` becomes a file in your vault. A `/note` goes into `assistant.db`, a local SQLite database the bot reads when you send `/notes`. For AI chat, the bot sends your message and the conversation context it includes to the configured OpenAI model.

Keep your vault outside the repository. Your `.env`, local database, and logs belong on your computer and should be covered by `.gitignore`.

## Features I’d like to build

- **A listening list.** Save a recommendation by artist and album, pull in details from Last.fm, and leave room for who recommended it and what caught my ear.
- **A reading shelf.** Capture a book title in Telegram, look up the author, and keep the reason I wanted to read it alongside the entry.
- **An end-of-day reflection.** Open a short prompt on purpose and save the answer with a reflection tag. An ordinary voice memo could stay an ordinary note.
- **Questions I can ask my vault.** Ask “Which records did friends recommend this month?” and get an answer with links back to the notes it came from.
