import pygame
import sys
import random # 敵のランダム生成用
import math # 距離演算

# 独学ゲーム開発！モチベを保てるかとの戦い！
# 1日1時間半年目安

#--------テンプレ---------
# def main():
#     pygame.init()                                   # Pygameの初期化
#     screen = pygame.display.set_mode((400, 300))    # 400 x 300の大きさの画面を作る
#     pygame.display.set_caption("これはゲームです")              # 画面上部に表示するタイトルを設定

#     while (1):
#         screen.fill((0,0,0))        # 画面を黒色に塗りつぶし
#         pygame.display.update()     # 画面を更新
#         # イベント処理
#         for event in pygame.event.get():
#             if event.type == QUIT:  # 閉じるボタンが押されたら終了
#                 pygame.quit()       # Pygameの終了(画面閉じられる)
#                 sys.exit()


# if __name__ == "__main__":
#     main()



# 初期化
pygame.init() # 前回のデータを引き継がない

# フォント作成
font = pygame.font.SysFont(None, 40) # pygameで文字を書くにはそれを画像化して、画面上に貼り付ける必要がある
# pygame.font.SysFont(Name, Size) e.g.) pygame.font.SysFont("arial", 40)

#-------画面とFPS--------

# 画面サイズ
width = 800
height = 600

# ウィンドウ生成
screen = pygame.display.set_mode((width, height))

# タイトル
pygame.display.set_caption("MY Vampire Survivors")

# FPS管理
clock = pygame.time.Clock()

#-----------------------
# プレイヤー設定
#-----------------------

player_size = 50

# プレイヤーの移動は(x, y)で表現する。

# プレイヤー座標（中央）
player_x = width // 2 
player_y = height // 2
player_speed = 5

# プレイヤーHP
player_hp = 100

# 無敵時間
invincible_timer = 0 # 現在の無敵残り時間 
invincible_duration = 60 # 無敵時間の長さ 60FPS = 1s

#------------------------
# ゲーム情報
#------------------------

score = 0
survival_time = 0
exp = 0
level = 1
exp_to_next_level = 50 # 次レベルに必要な経験値
game_over = False # ゲームオーバーかの判定

#---------------------
# 敵設定
#---------------------

# 敵の座標も(x,y)で表現
# enemy_x = 700
# enemy_y = 500

enemy_size = 20
enemy_speed = 2

enemies = []

for i in range(5): # 敵の生成数

    enemy_x = random.randint(0, width) # 画面の幅のうちランダムなx座標に生成
    enemy_y = random.randint(0, height) # 画面の高さのうちランダムなy座標に生成

    enemies.append([enemy_x, enemy_y]) 

# 敵スポーン管理
enemy_spawn_timer = 0
enemy_spawn_interval = 120 # 120 = 60FPS * 2 -> 2秒

#----------------------
# 弾設定
#----------------------

bullets = []

bullet_width = 10
bullet_height = 10

bullet_speed = 10

bullet_timer = 10
bullet_interval = 30

#----------------------------
# ゲーム描画
#----------------------------

# ゲームループ
running = True

# ゲームの基本
# while ():
# 更新
# 描画


while running:
    
    # FPSに依存しない時間管理
    dt = clock.tick(60) / 1000
    # survival_time更新
    survival_time += dt

    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # キー入力取得
    keys = pygame.key.get_pressed() # 現在押されている"キー一覧"を取得

    
    #------------自機移動処理--------------
    if not game_over: # 最初にゲームオーバーしているかどうかの判定->ゲームオーバー時に動かなくなる

        if keys[pygame.K_w]:
            player_y -= player_speed # 上方向((0, 0)が左上->xが大きいほど右、yが大きいほど下になる)

        if keys[pygame.K_s]:
            player_y += player_speed

        if keys[pygame.K_a]:
            player_x -= player_speed

        if keys[pygame.K_d]:
            player_x += player_speed

    #-------------敵追尾処理---------------
    
    # 以下は敵が一人のみの場合
        
    # if player_x > enemy_x:
        # enemy_x += enemy_speed # 自機の位置が敵の位置より右側のとき、右側にenemy_speed分移動する

    # if player_x < enemy_x:
        # enemy_x -= enemy_speed

    # if player_y > enemy_y:
        # enemy_y += enemy_speed

    # if player_y < enemy_y:
        # enemy_y -= enemy_speed

    for enemy in enemies: # enemiesの中から(x, y)を一個ずつ取り出す

        if player_x > enemy[0]:
            enemy[0] += enemy_speed

        if player_x < enemy[0]:
            enemy[0] -= enemy_speed

        if player_y > enemy[1]:
            enemy[1] += enemy_speed

        if player_y < enemy[1]:
            enemy[1] -= enemy_speed
    
    #---------------敵スポーン処理------------
    
    enemy_spawn_timer += 1

    if enemy_spawn_timer >= enemy_spawn_interval:
        enemy_x = random.randint(0, width)
        enemy_y = random.randint(0, height)

        enemies.append([enemy_x, enemy_y])

        enemy_spawn_timer = 0

    #---------------弾発射処理---------------
    
    bullet_timer += 1

    if bullet_timer >= bullet_interval:

        bullet_x = player_x + player_size // 2
        bullet_y = player_y + player_size // 2

        # bullets.append([bullet_x, bullet_y]) # インターバル時間が経ったら弾をbulletsに追加する(追従なし)
        
        # 一番近い敵を探す
        nearest_enemy = None
        nearest_distance = 999999

        for enemy in enemies:

            dx = enemy[0] - bullet_x
            dy = enemy[1] - bullet_y

            distance = math.sqrt(dx**2 + dy**2)

            if distance < nearest_distance: # 近くの敵に更新or更新しない
                nearest_distance = distance
                nearest_enemy = enemy
        
        if nearest_enemy: # if nearest_enemy != None:

            dx = nearest_enemy[0] - bullet_x
            dy = nearest_enemy[1] - bullet_y

            distance = math.sqrt(dx**2 + dy**2)

            if distance != 0:

                dx /= distance
                dy /= distance # 正規化　距離に応じて速度変化するのを防ぐ

            bullets.append([
                bullet_x, bullet_y, dx, dy
            ])
            
        bullet_timer = 0 # タイマーを初期化

    #-------弾移動処理-----------
    
    for bullet in bullets: # bulletsの中身は？[bullet_x, bullet_y]
        # bullet[0] += bullet_speed # bulletが右に飛ぶ処理
    
        bullet[0] += bullet[2] * bullet_speed
        bullet[1] += bullet[3] * bullet_speed

    
    #-------弾と敵の当たり判定---------
    
    # 以下は敵が一人の時
    # for bullet in bullets:

        # if(
        #     bullet[0] < enemy_x + enemy_size and
        #     bullet[0] + bullet_width > enemy_x and
        #     bullet[1] < enemy_y + enemy_size and
        #     bullet[1] + bullet_height > enemy_y
        # ):
        #     enemy_x = 700
        #     enemy_y = 500 # 敵と弾が衝突した時に敵の位置を初期化

        #     bullets.remove(bullet) # 弾が通り過ぎないように設定 -> 非貫通弾

    for bullet in bullets:
        
        for enemy in enemies:

            if(
                bullet[0] < enemy[0] + enemy_size and
                bullet[0] + bullet_width > enemy[0] and
                bullet[1] < enemy[1] + enemy_size and
                bullet[1] + bullet_height > enemy[1]
            ):
                enemies.remove(enemy)
                score += 10 # スコア加算
                exp += 10 # 経験値加算

                if bullet in bullets:
                    bullets.remove(bullet)

                break # 弾が消えた時にループを停止する　停止しないと消した弾をさらに処理しようとしてしまう

    # ----------あたり判定---------

    # 以下は敵が一人の場合
                  
    # if ( 
    #     player_x < enemy_x + enemy_size and
    #     player_x + player_size > enemy_x and
    #     player_y < enemy_y + enemy_size and
    #     player_y + player_size > enemy_y
    # ):
    #     player_hp -= 1
            
    # 無敵時間減少
    if invincible_timer > 0:
        invincible_timer -= 1 # 毎フレーム無敵時間を減少する（ただし無敵時間が発生している場合）

    for enemy in enemies:

        if ( 
            player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]
        ):
            if invincible_timer <= 0: # 敵とぶつかった時に無敵時間が0秒以内だった場合
                player_hp -= 10
                invincible_timer = invincible_duration # 無敵時間を初期化
    
    if exp >= exp_to_next_level:
        level += 1
        exp = 0

        exp_to_next_level += 25 # レベルがあがるごとに必要経験値量が増える

        bullet_interval -= 2

        if bullet_interval < 5:
            bullet_interval = 5 # 発射感覚の下限設定

    # ゲームオーバー
    if player_hp <= 0:
        game_over = True

    # 画面を黒で塗る
    screen.fill((0,0,0))
    
    # 白い四角を描写 <- これがキャラクターの基本
    # pygame.draw.rect(screen, (255,255,255), (375,275,50,50))
    # pygame.draw.rect(screen, (255, 255, 255), (0, 0, 50, 50)) # 座標変更
    # pygame.draw.rect(screen, (255, 255, 255), (375, 275, 100, 100)) # サイズ変更

    # プレイヤー描画(点滅処理)
    if invincible_timer % 10 < 5: # 無敵時の点滅表現 
        pygame.draw.rect(
            screen,
            (255,255,255), #とりあえず白い四角
            (player_x, player_y, player_size, player_size)
        )

    # 敵描画
    # 以下は敵が一人の場合
    # pygame.draw.rect(   # rect = rectangle(長方形) 今後pygame.Rectという形で出てくる。（これは当たり判定を持つ）
    #     screen,
    #     (255, 0, 0),
    #     (enemy_x, enemy_y, enemy_size, enemy_size)
    # )

    # 敵描画
    for enemy in enemies:

        pygame.draw.rect(
            screen,
            (255, 0, 0),
            (enemy[0], enemy[1], enemy_size, enemy_size)
        )

    for bullet in bullets:

        pygame.draw.rect(
            screen,
            (0, 255, 0), # 緑
            (bullet[0], bullet[1], bullet_width, bullet_height)
        )

    # HPテキスト作成
    hp_text = font.render(f"HP: {player_hp}", True, (255, 255, 255)) # fontを画像化している(具体的にはSurfaceオブジェクト)
    # font.render(表示文字, antialias(画像をなめらかにするか(True or False)), color)

    # Surfaceオブジェクトについて
    # pygameにおいては画面、画面、文字が全部Surfaceとして扱われる（screenは巨大Surface, hp_textは小型Surface、キャラ画像はSurface）というイメージ


    # HP描画
    screen.blit(hp_text, (10, 10)) # 超重要　画像を貼る
    # screen.blit(image, position)

    # スコア表示
    score_text = font.render(
        f"Score: {score}",
        True,
     (255, 255, 0)
    )

    screen.blit(score_text, (10, 50))
    
    # レベル表示
    level_text = font.render(
        f"Lv: {level}",
        True,
        (0, 255, 0)
    )

    screen.blit(level_text, (10, 130))
    
    # 経験値表示
    exp_text = font.render(
        f"Exp: {exp}/{exp_to_next_level}",
        True,
        (255, 0, 255)
    )
    
    screen.blit(exp_text, (10, 170))

    # 生存時間表示
    time_text = font.render(
        f"Time: {int(survival_time)}",
        True,
        (0, 255, 255)
    )

    screen.blit(time_text, (10, 90))

    # Game Over文字表示
    if game_over:
        game_over_text = font.render(
            "Game Over",
            True,
            (255, 0, 0)
        )

        screen.blit(game_over_text, (300, 250))

    # 画面更新
    pygame.display.update()

    # FPS
    # clock.tick(60)

    # 敵を全て倒した時に終了
    # if len(enemies) == 0:
    #   running = False

pygame.quit()
sys.exit()


