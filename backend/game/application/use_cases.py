
from game.domain.entities import Game
from game.infrastructure.persistence import MongoGameRepository

def create_game(game_id, players, config, status):
	game = Game(game_id=game_id, players=players, config=config, status=status)
	repo = MongoGameRepository()
	repo.save(game)
	return game
