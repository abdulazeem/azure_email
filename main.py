from azure.communication.email import EmailClient
import time

def send_email(connection_string: str, sender: str, recipient: str):
    POLLER_WAIT_TIME = 10  # seconds

    message = {
        "senderAddress": sender,
        "recipients": {
            "to": [{"address": recipient}]
        },
        "content": {
            "subject": "Test email from Python Sample",
            "plainText": "This is plaintext body of test email.",
            "html": "<html><h1>This is the html body of test email.</h1></html>",
        },
    }

    try:
        client = EmailClient.from_connection_string(connection_string)

        # Start sending
        poller = client.begin_send(message)

        if not poller.polling_method().get_initial_response():
            raise Exception("Poller did not start properly.")

        time_elapsed = 0

        # Polling loop
        while not poller.done():
            print("Email send polling in progress...")
            time.sleep(POLLER_WAIT_TIME)
            time_elapsed += POLLER_WAIT_TIME

            if time_elapsed > 18 * POLLER_WAIT_TIME:
                raise Exception("Polling timed out.")

        result = poller.result()

        if result["status"] == "Succeeded":
            print(f"Successfully sent email (operation id: {result['id']})")
        else:
            raise Exception(result.get("error"))
    except Exception as ex:
        print("Error:", ex)


# Example Usage:
if __name__ == "__main__":
    send_email(
        "endpoint=",
        "donotreply-asdfadsfadsf",
        "azeem"
    )
