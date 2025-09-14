
import os
from pymongo import MongoClient
from dotenv import load_dotenv
from game.domain.repositories import GameRepository
from game.domain.entities import Game

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '../../.env'))

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("MONGO_DB")

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
games_collection = db["games"]

class MongoGameRepository(GameRepository):
	def save(self, game: Game):
		games_collection.update_one(
			{"game_id": game.game_id},
			{"$set": game.to_dict()},
			upsert=True
		)

	def find_by_id(self, game_id):
		data = games_collection.find_one({"game_id": game_id})
		if data:
			return Game.from_dict(data)
		return None
