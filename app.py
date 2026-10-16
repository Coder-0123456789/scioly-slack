import os
import logging
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv
import check_master_doc
import threading
import time

load_dotenv()

logging.basicConfig(level=logging.INFO)

app = App(token=os.environ["BOT_TOKEN"])
client = app.client

default_channel_to_send_messages = "C0C5F0NHQPQ"

@app.command("/get-upcoming-tournaments")
def upcoming_tournaments(ack, say, command):
    global default_channel_to_send_messages
    if default_channel_to_send_messages == "":
        default_channel_to_send_messages = command["channel_id"]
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

def send_if_tournament_close():
    if default_channel_to_send_messages:
        blocks = check_master_doc.get_tournament_if_less_than_7_days()
        if blocks:
            client.chat_postMessage(
                channel=default_channel_to_send_messages,
                attachments=[
                    {
                        "color": "#36a64f",
                        "blocks": blocks
                    }
                ]
            )

def loop():
    while True:
        try:
            send_if_tournament_close()
        except Exception as e:
            print("Error:", e)

        time.sleep(60)

threading.Thread(target=loop, daemon=True).start()

if __name__ == "__main__":
    SocketModeHandler(
        app,
        os.environ["APP_TOKEN"]
    ).start()
