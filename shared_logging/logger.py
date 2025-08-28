# shared_logging/logger.py

from typing import Optional, Dict, Any
from fastapi import Request
from .producer import KafkaProducerSingleton


class KafkaLogger:
    def __init__(self, topic: str, source: str = "api"):
        self.topic = topic
        self.source = source

    async def log(
        self,
        event_type: str,
        message: str,
        user_id: Optional[str] = None,
        *,
        request: Optional[Request] = None,
        extra: Optional[Dict[str, Any]] = None,
    ):
        ip = None
        if request:
            ip = request.headers.get("x-forwarded-for", request.client.host)

        metadata = extra.copy() if extra else {}
        if ip:
            metadata["ip"] = ip

        log_data = {
            "event_type": event_type,
            "message": message,
            "user_id": user_id,
            "metadata": metadata,
            "source": self.source,
        }

        await KafkaProducerSingleton.send(self.topic, log_data)
