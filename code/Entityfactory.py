import random
from code.Background import Background
from code.Const import WIN_WIDTH, WIN_HEIGHT
from code.Enemy import Enemy
from code.Player import Player

class EntityFactory:
    @staticmethod
    def get_entity(entity_name: str, position=(0,0)):
        match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(5):
                    list_bg.append(Background(f'Level1Bg{i}', (0,0)))
                    list_bg.append(Background(f'Level1Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level2Bg':
                list_bg = []
                for i in range(4):
                    list_bg.append(Background(f'Level2Bg{i}', (0, 0)))
                    list_bg.append(Background(f'Level2Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level3Bg':
                list_bg = []
                for i in range(6):
                    list_bg.append(Background(f'Level3Bg{i}', (0, 0)))
                    list_bg.append(Background(f'Level3Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level4Bg':
                list_bg = []
                for i in range(7):
                    list_bg.append(Background(f'Level4Bg{i}', (0, 0)))
                    list_bg.append(Background(f'Level4Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level5Bg':
                list_bg = []
                for i in range(4):
                    list_bg.append(Background(f'Level5Bg{i}', (0, 0)))
                    list_bg.append(Background(f'Level5Bg{i}', (WIN_WIDTH, 0)))
                return list_bg
            case 'Level6Bg':
                list_bg = []
                for i in range(5): #For the first set of images
                    list_bg.append(Background(f'Level6Bg{i}', (0, 0)))
                for i in range(6): #For the second set of images
                    list_bg.append(Background(f'Level6_2Bg{i}', (WIN_WIDTH, 0)))
                for i in range(5): #For the third set of images
                    list_bg.append(Background(f'Level6_3Bg{i}', (2 * WIN_WIDTH, 0)))
                return list_bg
            case 'Player1':
                return Player('Player1', (10, WIN_WIDTH / 2 -200))
            case 'Player2':
                return Player('Player2', (10, WIN_WIDTH / 2 -100))
            case 'Enemy1':
                return Enemy('Enemy1', (WIN_WIDTH + 10,random.randint(40, WIN_HEIGHT - 40)))
            case 'Enemy2':
                return Enemy('Enemy2', (WIN_WIDTH + 10, random.randint(40, WIN_HEIGHT - 40)))