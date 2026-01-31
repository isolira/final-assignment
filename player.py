import random
import pygame as pg

explosion_sound = pg.mixer.Sound("assets/Explosion04-1(Short).mp3")
MAX_IX = 3
MAX_IY = 4
ANIMATION_STEPS = 20

class Stepper:
    """アニメーション"""
    def __init__(self, animation_steps = 20):
        self.steps = 0
        self.animation_steps = animation_steps
    def is_step(self):
        self.steps = self.steps + 1
        if self.steps == self.animation_steps:
            self.steps = 0
            return True
        return False

class Goal:
    """クリスタルの画像"""
    def __init__(self, img_file, position):
        self.img = pg.image.load(img_file)
        self.rect = pg.Rect(position[0], position[1], 32, 32)
        self.ix = 0
        self.GW = self.img.get_rect().width // MAX_IX
        self.GH = self.img.get_rect().height // MAX_IY
        self.stepper = Stepper(ANIMATION_STEPS)
    def blit(self, parent):
        if self.stepper.is_step():
            self.ix = (self.ix + 1) % MAX_IX
        parent.blit(self.img, self.rect, (self.ix * self.GW, 0, self.GW, self.GH))

class Bomb:
    """クリスタルの画像を中心とした爆破演出とクリスタルの座標"""
    def __init__(self, img_file, screen_rect, n):
        self.goals = []
        self.explosion_rects = []
        self.screen_rect = screen_rect
        for _ in range(n):
            x = random.randint(0, screen_rect.width - 32)
            y = random.randint(0, screen_rect.height - 32)
            self.goals.append(Goal(img_file, (x, y)))

    def blit(self, screen):
        self.explosion_rects.clear()
        for g in self.goals:
            g.blit(screen)
            self.explosion_rects += make_cross_rects(g.rect.center,self.screen_rect)

def make_cross_rects(center, screen_rect, tile=32):
    cx, cy = center
    rects = []
    rects.append(pg.Rect(cx-16, cy-16, tile, tile))
    y = cy - tile
    while y >= 0:
        rects.append(pg.Rect(cx-16, y-16, tile, tile))
        y -= tile
    y = cy + tile
    while y <= screen_rect.height:
        rects.append(pg.Rect(cx-16, y-16, tile, tile))
        y += tile
    x = cx - tile
    while x >= 0:
        rects.append(pg.Rect(x-16, cy-16, tile, tile))
        x -= tile
    x = cx + tile
    while x <= screen_rect.width:
        rects.append(pg.Rect(x-16, cy-16, tile, tile))
        x += tile
    return rects

def draw_explosion(screen, rects, color=(255, 0, 0, 128)):
    s = pg.Surface((32, 32), pg.SRCALPHA)
    s.fill(color)
    for r in rects:
        screen.blit(s, r.topleft)

def sound():
    """爆発音を鳴らす"""
    explosion_sound.play()

class Character:
    """プレイヤーの画像"""
    def __init__(self, img_file):
        self.img = pg.image.load(img_file)
        rect = self.img.get_rect()
        (self.GW, self.GH) = (rect.width / MAX_IX, rect.height / MAX_IY)

    def blit(self, parent, rect):
        parent.blit(self.img, rect, (0, 0, self.GW, self.GH))

class Player:
    """プレイヤーの動き"""
    def __init__(self, img_file):
        self.character = Character(img_file)
        self.rect = pg.Rect(0, 0, 32, 32)

    def blit(self, parent):
        mouse_pos = pg.mouse.get_pos()
        self.rect.center = mouse_pos
        self.character.blit(parent, self.rect)
