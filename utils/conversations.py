import json
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Generator, TypedDict


DATABASE_PATH = Path(__file__).resolve().parents[1] / "data" / "conversations.db"
NEW_CONVERSATION_TITLE = "Nouvelle conversation"


class ConversationSummary(TypedDict):
    id: str
    title: str
    updated_at: str


class Conversation(ConversationSummary):
    messages: list[dict[str, str]]


@contextmanager
def _connection() -> Generator[sqlite3.Connection, None, None]:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    messages TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            yield connection
    finally:
        connection.close()


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def list_conversations() -> list[ConversationSummary]:
    with _connection() as connection:
        rows = connection.execute(
            """
            SELECT id, title, updated_at
            FROM conversations
            WHERE messages != '[]'
            ORDER BY updated_at DESC
            """
        ).fetchall()

    return [
        {
            "id": row["id"],
            "title": row["title"],
            "updated_at": row["updated_at"],
        }
        for row in rows
    ]


def create_conversation() -> str:
    conversation_id = uuid.uuid4().hex

    with _connection() as connection:
        connection.execute(
            """
            DELETE FROM conversations
            WHERE messages = '[]'
            """
        )
        connection.execute(
            """
            INSERT INTO conversations (id, title, messages, updated_at)
            VALUES (?, ?, '[]', ?)
            """,
            (conversation_id, NEW_CONVERSATION_TITLE, _timestamp()),
        )

    return conversation_id


def get_conversation(conversation_id: str) -> Conversation:
    with _connection() as connection:
        row = connection.execute(
            """
            SELECT id, title, messages, updated_at
            FROM conversations
            WHERE id = ?
            """,
            (conversation_id,),
        ).fetchone()

    if row is None:
        raise KeyError(f"Conversation introuvable : {conversation_id}")

    return {
        "id": row["id"],
        "title": row["title"],
        "messages": json.loads(row["messages"]),
        "updated_at": row["updated_at"],
    }


def save_message(conversation_id: str, role: str, content: str) -> None:
    if role not in {"user", "assistant"}:
        raise ValueError(f"Rôle de message invalide : {role}")

    with _connection() as connection:
        row = connection.execute(
            """
            SELECT title, messages
            FROM conversations
            WHERE id = ?
            """,
            (conversation_id,),
        ).fetchone()

        if row is None:
            raise KeyError(f"Conversation introuvable : {conversation_id}")

        messages = json.loads(row["messages"])
        messages.append({"role": role, "content": content})
        title = row["title"]

        if role == "user" and title == NEW_CONVERSATION_TITLE:
            title = " ".join(content.split())
            if len(title) > 50:
                title = f"{title[:47].rstrip()}..."

        connection.execute(
            """
            UPDATE conversations
            SET title = ?, messages = ?, updated_at = ?
            WHERE id = ?
            """,
            (title, json.dumps(messages, ensure_ascii=False), _timestamp(), conversation_id),
        )
