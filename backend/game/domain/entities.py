
class Game:
	def __init__(self, game_id, players, config, status):
		self.game_id = game_id
		self.players = players  # Lista de jugadores
		self.config = config    # Configuración de la partida (dict)
		self.status = status    # Estado actual (str o enum)

	def to_dict(self):
		return {
			"game_id": self.game_id,
			"players": self.players,
			"config": self.config,
			"status": self.status
		}

	@staticmethod
	def from_dict(data):
		return Game(
			game_id=data.get("game_id"),
			players=data.get("players", []),
			config=data.get("config", {}),
			status=data.get("status", "")
		)
