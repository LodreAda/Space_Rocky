import sys
import random
import pygame
from pygame import Surface, Rect
from pygame.font import Font
from code import Const
from code.Const import WIN_HEIGHT, C_WHITE, MENU_OPTION, EVENT_ENEMY, C_GREEN, C_CYAN, EVENT_TIMEOUT, TIMEOUT_STEP,WIN_WIDTH
from code.Enemy import Enemy
from code.Entity import Entity
from code.EntityMediator import EntityMediator
from code.Entityfactory import EntityFactory
from code.Player import Player

class Level:
    def __init__(self, window, name, game_mode, player_score: list[int], timeout, spawn_time):
        self.name = name
        self.timeout = Const.TIMEOUT_LEVEL[self.name]
        self.window = window
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.spawn_time = spawn_time
        self.entity_list.extend(EntityFactory.get_entity(self.name + 'Bg'))
        player = EntityFactory.get_entity('Player1')
        player.score = player_score[0]
        self.entity_list.append(player)
        if game_mode in [MENU_OPTION[1]]:
            player = EntityFactory.get_entity('Player2')
            player.score = player_score[1]
            self.entity_list.append(player)
        pygame.time.set_timer(EVENT_ENEMY, self.spawn_time)
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)
    def run(self, player_score:list[int]):
        pygame.mixer_music.load(f'./asset/{self.name}.mp3')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()
        while True:
            clock.tick(60)
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.move()
                if isinstance(ent, (Player, Enemy)):
                    shot = ent.shot()
                    if shot is not None:
                        self.entity_list.append(shot)
                if ent.name == 'Player1':
                    self.level_text(14, f'Player1 - Health: {ent.health} ~ Score: {ent.score}', C_GREEN, (10, 2))
                if ent.name == 'Player2':
                    self.level_text(14, f'Player2 - Health: {ent.health} ~ Score: {ent.score}', C_CYAN, (10, 25))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_ENEMY:
                    choice = random.choice(('Enemy1', 'Enemy2'))
                    self.entity_list.append(EntityFactory.get_entity(choice))
                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout == 0:
                        for ent in self.entity_list:
                            if isinstance(ent, Player) and ent.name == 'Player1':
                                player_score[0] = ent.score
                            if isinstance(ent, Player) and ent.name == 'Player2':
                                player_score[1] = ent.score
                        return True
                found_player = any(isinstance(ent, Player) for ent in self.entity_list)
                if not found_player:
                    result = self.show_game_over()
                    if result == "menu":
                        return False
            #printed text
            self.level_text(14, f'fps: {clock.get_fps():.0f}', C_WHITE, (10, WIN_HEIGHT - 35))
            self.level_text(14, f'entidades: {len(self.entity_list)}', C_WHITE, (10, WIN_HEIGHT - 20))
            # Collisions
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)
            pygame.display.flip()
    def level_text(self, text_size:int, text:str, text_color:tuple, text_pos:tuple):
        text_font: Font = pygame.font.SysFont(name='Comic Sans MS', size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)
    def show_game_over(self):
        GameOver_img = pygame.image.load("./asset/GameOver.png")
        rect = GameOver_img.get_rect(center=(WIN_WIDTH // 2, WIN_HEIGHT // 2))
        pygame.mixer_music.load("./asset/GameOver.mp3")
        pygame.mixer_music.play(-1)
        running = True
        while running:
            self.window.fill((0, 0, 0))
            self.window.blit(GameOver_img, rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        pygame.mixer_music.stop()
                        return "menu"