"""Headless checks of the game rules: python -m unittest"""
import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import *
from player import Player
from shots import Shot


class GameTest(unittest.TestCase):
    def setUp(self):
        self.shots = pygame.sprite.Group()
        self.asteroids = pygame.sprite.Group()
        for cls, groups in (
            (Player, ()),
            (Shot, (self.shots,)),
            (Asteroid, (self.asteroids,)),
            (AsteroidField, ()),
        ):
            patcher = patch.object(cls, "containers", groups, create=True)
            patcher.start()
            self.addCleanup(patcher.stop)

    def press(self, player, key, dt):
        held = {k: False for k in (pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_s, pygame.K_SPACE)}
        held[key] = True
        with patch("pygame.key.get_pressed", return_value=held):
            player.update(dt)

    def test_w_and_s_move_in_opposite_directions(self):
        player = Player(100, 100)
        self.press(player, pygame.K_w, 0.1)
        self.assertEqual(player.position, (100, 100 + PLAYER_SPEED * 0.1))
        self.press(player, pygame.K_s, 0.1)
        self.assertEqual(player.position, (100, 100))

    def test_player_wraps_around_the_screen(self):
        player = Player(100, SCREEN_HEIGHT - 1)
        self.press(player, pygame.K_w, 0.1)
        self.assertAlmostEqual(player.position.y, PLAYER_SPEED * 0.1 - 1)

    def test_cooldown_limits_fire_rate_and_runs_while_trigger_is_released(self):
        player = Player(100, 100)
        self.press(player, pygame.K_SPACE, 0.01)
        self.press(player, pygame.K_SPACE, 0.01)
        self.assertEqual(len(self.shots), 1)
        self.press(player, pygame.K_a, PLAYER_SHOOT_COOLDOWN)
        self.press(player, pygame.K_SPACE, 0.01)
        self.assertEqual(len(self.shots), 2)

    def test_shots_are_removed_off_screen(self):
        shot = Shot(SCREEN_WIDTH, 100)
        shot.velocity = pygame.Vector2(PLAYER_SHOOT_SPEED, 0)
        shot.update(1)
        self.assertEqual(len(self.shots), 0)

    def test_new_asteroids_survive_their_first_frame(self):
        field = AsteroidField()
        for _ in range(200):
            field.update(ASTEROID_SPAWN_RATE + 0.1)
        self.asteroids.update(1 / 60)
        self.assertEqual(len(self.asteroids), 200)

    def test_large_asteroid_splits_and_smallest_does_not(self):
        big = Asteroid(100, 100, ASTEROID_MAX_RADIUS)
        big.velocity = pygame.Vector2(50, 0)
        big.split()
        self.assertEqual([a.radius for a in self.asteroids], [40, 40])
        self.asteroids.empty()
        Asteroid(100, 100, ASTEROID_MIN_RADIUS).split()
        self.assertEqual(len(self.asteroids), 0)


if __name__ == "__main__":
    unittest.main()
