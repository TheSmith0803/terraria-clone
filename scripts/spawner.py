import math

from .world import BiomeType
from .entities import *

class Spawner:
    """The spawner class. Handles spawning of entites."""
    def __init__(self, game, world, tilemap, player, entities):
        self.game = game
        self.world = world
        self.tilemap = tilemap
        self.player = player
        self.entities = entities
        self.dist_check_count = 0

    def spawn(self):
        
        if self.world.biome == BiomeType.OVERWORLD:
            slime_spawn_chance = random.randint(1, 1000)
            if slime_spawn_chance == 750:
                print('spawn green_slime\n')
                self.entities.append(Slime(self.game, self.tilemap, 'green', 'slime', [self.player.pos[0] + random.choice([-self.game.display_res[0], self.game.display_res[0]]), self.world.surface_height*16 - 20]))
        
    def despawn_check(self):
        """Checks every entity every 20 seconds. If entity is outside viewport, it is despawned."""
        if self.dist_check_count == 1200:
            self.dist_check_count = -1
            for indx, e in enumerate(self.entities):
                dist = pygame.Vector2(self.player.entity_rect.center[0] - e.entity_rect.center[0], self.player.entity_rect.center[1] - e.entity_rect.center[1])
                magnitude = math.sqrt(dist[0]*dist[0] + dist[1]*dist[1])
                if magnitude > self.game.display_res[0]//2 + e.size[0]:
                    print(f'despawn {e.type}\n')
                    self.entities.pop(indx)

        self.dist_check_count += 1
        
