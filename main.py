import os
import logging
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

app_token=os.environ.get("SLACK_APP_TOKEN")
bot_token=os.environ.get("SLACK_BOT_TOKEN")
user_token=os.environ.get("SLACK_USER_TOKEN")
signing_secret=os.environ.get("SLACK_SIGNING_SECRET")

app=App(token=bot_token, signing_secret=signing_secret)

@app.command("/subscribe")
def handle_some_command(ack, respond, command, logger):
    ack()

    if "opt-in" in command.get("text"):
        pass
    elif "opt-out" in command.get("text"):
        pass
    else:
        respond("Please specify 'opt-in' or 'opt-out'.")

if __name__ == "__main__":
    if app_token:
        SocketModeHandler(app, app_token).start()
    else:
        app.start(port=int(os.environ.get("PORT", 3000)))
