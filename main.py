import pygame as pg      # PyGame をインポートし、pg という名前で使えるようにする。
import sys               # sys モジュールをインポートする（終了処理で使う）。
pg.init()
pg.mixer.init()
import stages

# 1. ゲームの準備をする。
screen = pg.display.set_mode((1000, 750))
clock = pg.time.Clock()
stage = stages.Playing(screen)

# 2. メインループ
while True:
    # 2-1 画面を初期化する。
    screen.fill(pg.Color("WHITE"))  # 画面を白色で塗りつぶす。

    # 2-3. 絵を描いたり、判定したりする。
    stage = stage.blit(screen, clock)

    # 2-4. 画面を表示する。
    pg.display.update()
    clock.tick(60) # 画面の更新を1秒間に60回以下のスピードに設定する。

    # 2-5. 閉じるボタンが押されたら終了する。
    for event in pg.event.get():  # イベント一覧を取得して、各イベントを調べる。
        if event.type == pg.QUIT: # もし、閉じるボタンが押されたら。
            pg.quit()             # PyGame を終了する。これだけではウィンドウは閉じない。
            sys.exit()            # ウィンドウを閉じて、プログラムを終了する。
