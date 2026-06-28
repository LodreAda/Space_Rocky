import sys
import pygame
from code import Const
from code.Const import WIN_WIDTH, WIN_HEIGHT, MENU_OPTION
from code.Level import Level
from code.Menu import Menu
from code.Score import Score

def calculate_spawn_time(level_number, score, elapsed_time):
    base = Const.SPAWN_TIME_BASE * (Const.SPAWN_REDUCTION ** (level_number - 1))
    if score[0] + score[1] > 1000:
        base *= 0.9
    if elapsed_time > 30000:
        base *= 0.8
    return max(int(base), Const.SPAWN_TIME_MIN)
class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))
    def run(self):
        while True:
            score = Score(self.window)
            menu = Menu(self.window)
            menu_return = menu.run()
            if menu_return in [MENU_OPTION[0], MENU_OPTION[1]]:
                player_score = [0, 0]  # [Player1, Player2]
                # Level 1
                spawn_time = calculate_spawn_time(1, player_score, 0)
                level = Level(self.window, "Level1", menu_return, player_score,
                              Const.TIMEOUT_LEVEL["Level1"], spawn_time)
                level_return = level.run(player_score)
                if level_return:
                    # Level 2
                    spawn_time = calculate_spawn_time(2, player_score, Const.TIMEOUT_LEVEL["Level1"])
                    level = Level(self.window, "Level2", menu_return, player_score,
                                  Const.TIMEOUT_LEVEL["Level2"], spawn_time)
                    level_return = level.run(player_score)
                    if level_return:
                        # Level 3
                        spawn_time = calculate_spawn_time(3, player_score, Const.TIMEOUT_LEVEL["Level2"])
                        level = Level(self.window, "Level3", menu_return, player_score,
                                      Const.TIMEOUT_LEVEL["Level3"], spawn_time)
                        level_return = level.run(player_score)
                        if level_return:
                            # Level 4
                            spawn_time = calculate_spawn_time(4, player_score, Const.TIMEOUT_LEVEL["Level3"])
                            level = Level(self.window, "Level4", menu_return, player_score,
                                          Const.TIMEOUT_LEVEL["Level4"], spawn_time)
                            level_return = level.run(player_score)
                            if level_return:
                                # Level 5
                                spawn_time = calculate_spawn_time(5, player_score, Const.TIMEOUT_LEVEL["Level4"])
                                level = Level(self.window, "Level5", menu_return, player_score,
                                              Const.TIMEOUT_LEVEL["Level5"], spawn_time)
                                level_return = level.run(player_score)
                                if level_return:
                                    # Level 6
                                    spawn_time = calculate_spawn_time(6, player_score, Const.TIMEOUT_LEVEL["Level5"])
                                    level = Level(self.window, "Level6", menu_return, player_score,
                                                  Const.TIMEOUT_LEVEL["Level6"], spawn_time)
                                    level_return = level.run(player_score)
                                    if level_return:
                                        score.save(menu_return, player_score)
            elif menu_return == MENU_OPTION[2]:
                player_score = [0, 0]
                # Level 1
                level = Level(self.window, "Level1", menu_return, player_score,
                              Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                level_return = level.run(player_score)
                if level_return:
                    # Level 2
                    level = Level(self.window, "Level2", menu_return, player_score,
                                  Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                    level_return = level.run(player_score)
                    if level_return:
                        # Level 3
                        level = Level(self.window, "Level3", menu_return, player_score,
                                      Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                        level_return = level.run(player_score)
                        if level_return:
                            # Level 4
                            level = Level(self.window, "Level4", menu_return, player_score,
                                          Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                            level_return = level.run(player_score)
                            if level_return:
                                # Level 5
                                level = Level(self.window, "Level5", menu_return, player_score,
                                              Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                                level_return = level.run(player_score)
                                if level_return:
                                    # Level 6
                                    level = Level(self.window, "Level6", menu_return, player_score,
                                                  Const.TIMEOUT_HARD, Const.SPAWN_HARD)
                                    level_return = level.run(player_score)
                                    if level_return:
                                        score.save(menu_return, player_score)
            elif menu_return == MENU_OPTION[3]:
                score.show()
            elif menu_return == MENU_OPTION[4]:
                pygame.quit()
                quit()
            else:
                pygame.quit()
                sys.exit()