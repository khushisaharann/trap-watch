import logging
from pymongo import MongoClient
from trapwatch.config import CONFIG

logger = logging.getLogger(__name__)


class Manager:
    def __init__(self):
        self.__client = MongoClient(
            CONFIG["mongodb"]["uri"]
        )

    def get_client(self):
        return self.__client
