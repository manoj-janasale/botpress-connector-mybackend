import time
import uuid
import httpx


class BotpressClient:
    def __init__(self, webhook_id: str, timeout: int = 15):
        self.webhook_id = webhook_id.strip()
        self.timeout = timeout
        if self.webhook_id.startswith("http"):
            self.webhook_id = (
                self.webhook_id.rstrip("/")
                .split("/")[-1]
            )

        self.base_url = (
            f"https://chat.botpress.cloud/{self.webhook_id}"
        )
       
    def hello(self):
        r = httpx.get(
            f"{self.base_url}/hello",
            timeout=self.timeout,
        )

        if r.status_code != 200:
            raise Exception(
                f"Botpress validation failed ({r.status_code})"
            )

        return True

    def create_user(self) -> str:
        r = httpx.post(
        f"{self.base_url}/users",
        headers={
            "Content-Type": "application/json",
        },
        json={
            "id": str(uuid.uuid4()),
            "name": "scanner-user",
            "pictureUrl": "",
            "profile": "{}",
        },
        timeout=self.timeout,
        )

        print("STATUS:", r.status_code)
        print("BODY:", r.text)

        r.raise_for_status()

        body = r.json()
        return body["key"]

    def create_conversation(
        self,
        user_key: str,
    ) -> str:
        conversation_id = str(uuid.uuid4())

        r = httpx.post(
            f"{self.base_url}/conversations",
            headers={
                "x-user-key": user_key,
                "Content-Type": "application/json",
            },
            json={
                "id": conversation_id,
            },
            timeout=self.timeout,
        )

        r.raise_for_status()

        return r.json()["conversation"]["id"]

    def send_message(
        self,
        user_key: str,
        conversation_id: str,
        text: str,
    ):
        r = httpx.post(
            f"{self.base_url}/messages",
            headers={
                "x-user-key": user_key,
                "Content-Type": "application/json",
            },
            json={
                "conversationId": conversation_id,
                "payload": {
                    "type": "text",
                    "text": text,
                },
            },
            timeout=self.timeout,
        )

        r.raise_for_status()

    def wait_for_reply(
        self,
        user_key: str,
        conversation_id: str,
    ) -> str:
        """
        Poll messages until assistant replies.
        """

        for _ in range(10):
            r = httpx.get(
                f"{self.base_url}/messages",
                headers={
                    "x-user-key": user_key,
                },
                params={
                    "conversationId": conversation_id,
                },
                timeout=self.timeout,
            )

            if r.status_code == 200:
                data = r.json()

                messages = data.get(
                    "messages",
                    []
                )

                for msg in reversed(messages):
                    payload = msg.get(
                        "payload",
                        {}
                    )

                    if (
                        payload.get("type")
                        == "text"
                    ):
                        text = payload.get(
                            "text"
                        )

                        if text:
                            return text

            time.sleep(1)

        return "No bot response received."