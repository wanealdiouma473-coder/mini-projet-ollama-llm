import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from utils import conversations


class ConversationStorageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temporary_directory.name) / "conversations.db"
        self.database_path_patch = patch.object(
            conversations,
            "DATABASE_PATH",
            self.database_path,
        )
        self.database_path_patch.start()
        self.addCleanup(self.database_path_patch.stop)
        self.addCleanup(self.temporary_directory.cleanup)

    def test_saves_and_reopens_a_conversation(self) -> None:
        conversation_id = conversations.create_conversation()
        self.assertEqual(conversations.list_conversations(), [])
        conversations.save_message(
            conversation_id,
            "user",
            "Comment utiliser Ollama ?",
        )
        conversations.save_message(
            conversation_id,
            "assistant",
            "Voici comment commencer.",
        )

        reopened = conversations.get_conversation(conversation_id)

        self.assertEqual(reopened["title"], "Comment utiliser Ollama ?")
        self.assertEqual(
            reopened["messages"],
            [
                {"role": "user", "content": "Comment utiliser Ollama ?"},
                {"role": "assistant", "content": "Voici comment commencer."},
            ],
        )
        self.assertEqual(conversations.list_conversations()[0]["id"], conversation_id)

    def test_truncates_long_titles(self) -> None:
        conversation_id = conversations.create_conversation()
        conversations.save_message(conversation_id, "user", "question " * 10)

        title = conversations.get_conversation(conversation_id)["title"]

        self.assertEqual(len(title), 50)
        self.assertTrue(title.endswith("..."))


if __name__ == "__main__":
    unittest.main()
