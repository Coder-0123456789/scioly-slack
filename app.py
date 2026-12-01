import logging
import os
import threading
import time

from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

import check_master_doc

load_dotenv()

logging.basicConfig(level=logging.INFO)

app = App(token=os.environ["BOT_TOKEN"])
client = app.client

allen_user_id = "<!U0C5DM42RC5>"

@app.command("/get-upcoming-tournaments")
def upcoming_tournaments(ack, say, command):
    ack()
    say(
        text=f"<@{command["user_id"]}> requested /get-upcoming-tournaments",
        attachments=[
            {
                "color": "#36a64f",
                "blocks": check_master_doc.get_upcoming()
            }
        ]
    )

@app.command("/search-person")
def search_person(ack, say, command):
    global default_channel_to_send_messages
    if default_channel_to_send_messages == "":
        default_channel_to_send_messages = command["channel_id"]
    ack()
    say(
        text=f"<@{command["user_id"]}> requested /search-person",
        attachments=[
            {
                "color": "#36a64f",
                "blocks": check_master_doc.search_person(command["text"])
            }
        ]
    )

@app.event("message")
def handle_message_events(body):
    pass

def update():
    check_master_doc.update()

def loop():
    while True:
        try:
            update()
        except Exception as e:
            print("Error:", e)

        time.sleep(3600)

threading.Thread(target=loop, daemon=True).start()

if __name__ == "__main__":
    SocketModeHandler(
        app,
        os.environ["APP_TOKEN"]
    ).start()
