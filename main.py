import pygame
import random
import sys

# Inicializa o pygame
pygame.init()

# Configurações da janela
LARGURA = 800
ALTURA = 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Hello Kitty - Coletando Corações 💖")

# Cores
ROSA = (255, 182, 193)
BRANCO = (255, 255, 255)
VERMELHO = (255, 100, 100)
PRETO = (0, 0, 0)

# Fonte
fonte = pygame.font.SysFont("comic sans ms", 32)

# Configurações da Hello Kitty
kitty_tam = 80
kitty = pygame.Rect(LARGURA//2 - kitty_tam//2, ALTURA - kitty_tam - 10, kitty_tam, kitty_tam)
velocidade_kitty = 8

# Corações
coracao_tam = 40
coracoes = []
velocidade_coracao = 5
tempo_spawn = 30  # frames entre novos corações

# Pontos e vidas
pontos = 0
vidas = 3

# Relógio
clock = pygame.time.Clock()

# Função para criar um novo coração
def novo_coracao():
    x = random.randint(0, LARGURA - coracao_tam)
    y = -coracao_tam
    return pygame.Rect(x, y, coracao_tam, coracao_tam)

# Função para desenhar texto
def texto(msg, tamanho, cor, x, y):
    fonte_local = pygame.font.SysFont("comic sans ms", tamanho, True)
    render = fonte_local.render(msg, True, cor)
    TELA.blit(render, (x, y))

# Função principal do jogo
def jogo():
    global pontos, vidas, coracoes
    pontos = 0
    vidas = 3
    coracoes = []
    frame = 0
    rodando = True

    while rodando:
        clock.tick(60)
        TELA.fill(ROSA)

        # Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Movimento
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and kitty.left > 0:
            kitty.x -= velocidade_kitty
        if teclas[pygame.K_RIGHT] and kitty.right < LARGURA:
            kitty.x += velocidade_kitty

        # Gerar corações
        frame += 1
        if frame >= tempo_spawn:
            frame = 0
            coracoes.append(novo_coracao())

        # Atualizar corações
        for coracao in list(coracoes):
            coracao.y += velocidade_coracao

            if coracao.colliderect(kitty):
                pontos += 1
                coracoes.remove(coracao)
            elif coracao.y > ALTURA:
                coracoes.remove(coracao)
                vidas -= 1

        # Desenhar Hello Kitty (retângulo branco por enquanto)
        pygame.draw.rect(TELA, BRANCO, kitty, border_radius=20)

        # Desenhar corações (retângulos vermelhos)
        for c in coracoes:
            pygame.draw.rect(TELA, VERMELHO, c, border_radius=20)

        # Mostrar pontos e vidas
        texto(f"Pontos: {pontos}", 28, PRETO, 10, 10)
        texto(f"Vidas: {vidas}", 28, PRETO, 10, 50)

        # Verificar fim de jogo
        if vidas <= 0:
            fim_de_jogo(pontos)
            rodando = False

        pygame.display.update()

# Tela de Game Over
def fim_de_jogo(pontos):
    TELA.fill(ROSA)
    texto("GAME OVER 💔", 64, VERMELHO, LARGURA//2 - 200, ALTURA//2 - 100)
    texto(f"Sua pontuação: {pontos}", 36, PRETO, LARGURA//2 - 130, ALTURA//2)
    texto("Pressione ESPAÇO para jogar de novo ou ESC para sair", 24, PRETO, LARGURA//2 - 300, ALTURA//2 + 60)
    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    jogo()
                    esperando = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

# Inicia o jogo
jogo()



