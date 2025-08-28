# shared_logging/producer.py

import json
from aiokafka import AIOKafkaProducer
from typing import Optional


class KafkaProducerSingleton:
    _producer: Optional[AIOKafkaProducer] = None

    @classmethod
    async def init(cls, bootstrap_servers: str):
        if cls._producer is None:
            cls._producer = AIOKafkaProducer(
                bootstrap_servers=bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode("utf-8")
            )
            await cls._producer.start()

    @classmethod
    async def send(cls, topic: str, value: dict):
        if cls._producer is None:
            raise RuntimeError("Kafka producer not initialized")
        await cls._producer.send(topic, value)

    @classmethod
    async def shutdown(cls):
        if cls._producer:
            await cls._producer.stop()
            cls._producer = None
