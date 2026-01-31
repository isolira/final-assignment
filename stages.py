import random
import time
import pygame as pg
import player as p

class Stage:
    """ゲーム画面"""
    def blit(self, screen):
        pass

class Timer:
    """制限時間"""
    def __init__(self,limit):
        self.start = time.time()
        self.limit=limit
        self.font = pg.font.SysFont(None, 40)

    def limit_time(self):
        remain = self.limit - int(time.time() - self.start)
        return max(0, remain)

    def is_timeup(self):
        return self.limit_time() <= 0

    def blit(self, parent):
        sec = self.limit_time()
        img = self.font.render(str(sec), True, pg.Color("BLACK"))
        r = img.get_rect()
        pr = parent.get_rect()
        pos = (pr.width - r.width - 10, 10)
        parent.blit(img, pos)

class Playing(Stage):
    """プレイ中の動き"""
    def __init__(self, screen):
        self.timer = Timer(60)
        self.player = p.Player("assets/woman_warrior.png")
        self.wave1 = p.Bomb("assets/crystal.png",screen.get_rect(),8)
        self.wave_explosion_active = False
        self.goals_initialized = False
        self.current_goal_index = 0

    def blit(self, screen, clock):
        self.player.blit(screen)
        count_time = self.timer.limit_time()
        if count_time % 3 == 0:
            if not self.goals_initialized:
                for g in self.wave1.goals:
                    g.rect.x = random.randint(0, screen.get_width() - 32)
                    g.rect.y = random.randint(0, screen.get_height() - 32)
                self.goals_initialized = True 
            self.wave1.blit(screen)
            self.wave_explosion_active = False
        else:
            self.goals_initialized = False

        if (count_time+1) % 3 == 0:
            self.wave_explosion_active = True
            p.sound()
            for g in self.wave1.goals:
                cross_rects = p.make_cross_rects(g.rect.center, screen.get_rect())
                p.draw_explosion(screen, cross_rects, color=(255,0,0,128))
                for r in cross_rects:
                    if self.player.rect.colliderect(r):
                        return GameOver(screen)
        else:
            self.wave_explosion_active = False

        if self.timer.is_timeup():
            return GameClear(screen)
        self.timer.blit(screen)
        return self

class GameOver(Stage):
    """ゲームオーバー画面"""
    def __init__(self, screen):
        self.surf = pg.Surface((screen.get_width(), screen.get_height()), pg.SRCALPHA)
        self.surf.fill(pg.Color("WHITE"))
        font = pg.font.SysFont(None, 100)
        text = font.render("GAME OVER!", True, pg.Color("RED"))
        text_rect = text.get_rect(center = self.surf.get_rect().center)
        self.steps = 0
        self.surf.blit(text, text_rect)

    def blit(self, screen, clock):
        self.steps = self.steps + 1
        keys = pg.key.get_pressed()
        mouses = pg.mouse.get_pressed()
        screen.blit(self.surf, (0, 0))
        # 60フレームの間は操作があっても何もしない（1秒はクリア画面を表示する）。
        # その後キー操作、マウス操作が何かあれば、Playing ステージに戻る。
        if self.steps > 60 and (any(keys) or any(mouses)):
            return Playing(screen)
        return self

class GameClear(Stage):
    """ゲームクリア画面"""
    def __init__(self, screen):
        self.steps = 0
        self.surf = pg.Surface((screen.get_width(), screen.get_height()), pg.SRCALPHA)
        self.surf.fill(pg.Color("WHITE"))
        font = pg.font.SysFont(None, 100)
        text = font.render("GAME CLEAR!", True, pg.Color("BLUE"))
        text_rect = text.get_rect(center = self.surf.get_rect().center)
        self.surf.blit(text, text_rect)

    def blit(self, screen, clock):
        self.steps = self.steps + 1
        keys = pg.key.get_pressed()
        mouses = pg.mouse.get_pressed()
        screen.blit(self.surf, (0, 0))
        # 60フレームの間は操作があっても何もしない（1秒はクリア画面を表示する）。
        # その後キー操作、マウス操作が何かあれば、Playing ステージに戻る。
        if self.steps > 60 and (any(keys) or any(mouses)):
            return Playing(screen)
        return self
