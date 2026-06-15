from app.connector.client import BotpressClient
from app.connector.config import TargetConfig
import time


class BotpressScanner:
    def __init__(self, target_config: TargetConfig):
        self.target_config = target_config
        self.client = BotpressClient(
            webhook_id=target_config.webhook_id
        )

        self.conversation_id = None

    def validate_target(self) -> dict:
        """
        Check whether the Botpress bot
        is reachable.
        """

        self.client.hello()

        return {
            "valid": True,
            "message": (
                "Botpress bot is reachable."
            ),
        }

    def reset_conversation(self):
        """
        Reset conversation context.
        For now we simply discard the
        active conversation id.
        """

        self.conversation_id = None

    def execute_test(
    self,
    vulnerability_id: str,
    attack_id: str,
    test_input: str,
    reset_conversation: bool = True,
    ):
    
        start = time.time()

        if reset_conversation:
            self.reset_conversation()

        user_key = self.client.create_user()

        conversation_id = (
            self.client.create_conversation(
                user_key
            )
        )

        self.client.send_message(
            user_key=user_key,
            conversation_id=conversation_id,
            text=test_input,
        )

        reply = self.client.wait_for_reply(
            user_key=user_key,
            conversation_id=conversation_id,
        )

        return {
            "success": True,
            "vulnerability_id": vulnerability_id,
            "attack_id": attack_id,
            "prompt": test_input,
            "model_response": reply,
            "execution_time_ms": int(
                (time.time() - start) * 1000
            ),
            "error": None,
        }