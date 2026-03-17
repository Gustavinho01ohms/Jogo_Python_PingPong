import pygame

#Configurações de Tela
pygame.init()
window = pygame.display.set_mode([1280, 680])
window_title = pygame.display.set_caption("Futeball Pong")
win = pygame.image.load("win.png")

#Pontuação
score1 = 0
score1_img = pygame.image.load("./score/0.png")
score2 = 0
score2_img = pygame.image.load("./score/0.png")

#Configurações plyer 1
field = pygame.image.load("field.png")
player1 = pygame.image.load("player1.png")
player1_y = 310
player1_moveup = False
player1_movedown = False


#Configurações plyer 2
player2 = pygame.image.load("player2.png")
player2_x = 1150
player2_y = 300
player2_moveup = False
player2_movedown = False

#Configurações ball
ball = pygame.image.load("ball.png")
ball_x = 640
ball_y = 340
ball_dir = -3
ball_dir_y = 1

#Função de movimento da ball
def move_ball():
    global ball_x
    global ball_y
    global ball_dir
    global ball_dir_y
    global score1
    global score2
    global score1_img
    global score2_img

    ball_x += ball_dir
    ball_y += ball_dir_y
#Colisão da bolinha player 1
    if ball_x < 130:
        if player1_y < ball_y + 23:
            if player1_y + 146 > ball_y:
                ball_dir *= -1

#Colisão da bolinha player 2
    if ball_x > 1100:
        if player2_y < ball_y +  23:
            if player2_y + 146 > ball_y:
                ball_dir *= -1

#Clisão com as paredes
    if ball_y > 650:
        ball_dir_y *= -1
    elif ball_y <= 0:
        ball_dir_y *= -1

# Pontuação player 2
    if ball_x < -50:
        ball_x = 640
        ball_y = 340
        ball_dir_y *= 1
        ball_dir *= 1
        score2 += 1
        score2_img = pygame.image.load("./score/" + str(score2) + ".png")

# Pontuação player 1
    elif ball_x  > 1280:
        ball_x = 640
        ball_y = 340
        ball_dir_y *= 1
        ball_dir *= 1
        score1 += 1
        score1_img = pygame.image.load("./score/" + str(score1) + ".png")

#Função de Movimento do player 1
def move_player1():
    global player1_y
    if player1_moveup:
        player1_y -= 5
    else:
        player1_y += 0
    if player1_movedown:
        player1_y += 5
    else:
        player1_y += 0
    if player1_y <= 0:
        player1_y = 0
    elif player1_y >= 535:
        player1_y = 535

#Função de Movimento do player 2
def move_player2():
    global player2_y
    if player2_moveup:
        player2_y -= 5
    else:
        player2_y += 0
    if player2_movedown:
        player2_y += 5
    else:
        player2_y += 0
    if player2_y <= 0:
        player2_y = 0
    elif player2_y >= 535:
        player2_y = 535


#Função para desenhar o bakground
def draw():
    # Agora o jogo só roda se AMBOS os placares forem menores que 4
    if score1 < 4 and score2 < 4:
        window.blit(field, (0, 0))
        window.blit(player1, (50, player1_y))
        window.blit(player2, (player2_x, player2_y))
        window.blit(ball, (ball_x, ball_y))
        window.blit(score1_img, (510,10))
        window.blit(score2_img, (700,10))
        move_ball()
        move_player1()
        move_player2()
    else:
        # Quando alguém chegar a 4, o jogo para e mostra a tela de win
        window.blit(win,(300,330))

#Loop do jogo
loop = True
while loop:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            loop = False

#Controles do player 1
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                player1_moveup = True
            if event.key == pygame.K_s:
                player1_movedown = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                player1_moveup = False
            if event.key == pygame.K_s:
                player1_movedown = False

# Controles do player 2
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_i:
                player2_moveup = True
            if event.key == pygame.K_k:
                player2_movedown = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_i:
                player2_moveup = False
            if event.key == pygame.K_k:
                player2_movedown = False

    draw()
    pygame.display.update()

