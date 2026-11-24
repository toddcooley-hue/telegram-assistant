Personal Field Assistant
A Python bot for capturing ideas from Telegram and saving them to an Obsidian vault. I built it because I often think of something worth keeping when I’m away from my desk. Sending a message from my phone gives me a quick way to leave a Markdown note I can find and edit later.
Try a capture
Send the bot a message like this in your private Telegram chat:
/capture Listen to the new RÓIS record and revisit the vocal arrangement on the opening track.
Open the Telegram Inbox folder in your Obsidian vault to find the note. The capture workflow writes Markdown directly to the vault. For shorter notes you want to keep in the bot, use /note <text> and list them with /notes. Those notes live in a local SQLite database. Plain text messages use the configured OpenAI chat model.
Run it on Windows
You’ll need Python with the Windows py launcher, a Telegram bot token from BotFather, your numeric Telegram user ID, an OpenAI API key, and the path to an existing Obsidian vault.

From the project folder, create a virtual environment and install the bot’s Python dependencies:
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install python-telegram-bot python-dotenv openai
Create a file named .env beside assistant.py. Replace the example values with your own. Forward slashes work in Windows vault paths.
TELEGRAM_BOT_TOKEN=your-telegram-bot-token
TELEGRAM_USER_ID=your-numeric-telegram-id
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-4.1-mini
OBSIDIAN_VAULT=C:/Users/YourName/Documents/YourVault
Start the bot:
.\.venv\Scripts\python.exe assistant.py
Keep the terminal open and send /help in Telegram to see the commands your running version supports. Press Ctrl+C in the terminal to stop it.
Where the data goes
Item	Destination
Messages sent to the bot	Telegram delivers them to the Python process running on your computer.
Captured Markdown notes	The Telegram Inbox in the vault selected by OBSIDIAN_VAULT.
Notes saved with /note	A local SQLite file named assistant.db.
AI chat messages	The configured OpenAI model receives the prompt and any conversation context the bot includes.


Keep your personal vault outside the repository. Keep real credentials in the local .env file and exclude it, the SQLite database, and any runtime logs from Git.