
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Handles CRUD operations for the Austin Animal Center database."""

    def __init__(self, username, password):
        """Connect to MongoDB using the provided credentials."""
        self.client = MongoClient(
            "mongodb://localhost:27017/",
            username=username,
            password=password,
            authSource="admin"
        )
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

        # Check that MongoDB is accessible.
        self.client.admin.command("ping")

    def create(self, data):
        """Insert a new animal record."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print(f"Create error: {error}")
            return False

    def read(self, query):
        """Find animal records matching the query."""
        if not isinstance(query, dict):
            return []

        try:
            return list(self.collection.find(query))
        except PyMongoError as error:
            print(f"Read error: {error}")
            return []

    def update(self, query, new_values):
        """Update all records matching the query."""
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(new_values, dict) or not new_values:
            return 0

        try:
            result = self.collection.update_many(
                query, {"$set": new_values}
            )
            return result.modified_count
        except PyMongoError as error:
            print(f"Update error: {error}")
            return 0

    def delete(self, query):
        """Delete all records matching the query."""
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print(f"Delete error: {error}")
            return 0
