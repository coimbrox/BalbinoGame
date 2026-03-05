import pygame
import sys
import random
import os
import json
from datetime import datetime

# Inicialização
pygame.init()
LARGURA, ALTURA = 400, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flap Balbino")
relogio = pygame.time.Clock() 
fonte = pygame.font.Font(None, 36)
fonte_pequena = pygame.font.Font(None, 24)

# Cores
BRANCO = (255, 255, 255)
AZUL = (135, 206, 235)
VERDE = (0, 255, 0)
PRETO = (0, 0, 0)
AMARELO = (255, 255, 0)

# Carregar assets
try:
    bird_img = pygame.image.load(os.path.join('assets', 'bird.png'))
    bird_img = pygame.transform.scale(bird_img, (40, 40))
    usar_imagem_bird = True
except:
    usar_imagem_bird = False
    print("Aviso: Imagem do bird não encontrada, usando retângulo")

# Estados do jogo
MENU = 0
JOGANDO = 1
GAME_OVER = 2
RANKING = 3
CADASTRO_NOME = 4
estado = MENU

# Sistema de Ranking
RANKING_FILE = "ranking.json"

def carregar_ranking():
    """Carrega o ranking do arquivo JSON"""
    if os.path.exists(RANKING_FILE):
        try:
            with open(RANKING_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def salvar_ranking(ranking):
    """Salva o ranking no arquivo JSON"""
    try:
        with open(RANKING_FILE, 'w') as f:
            json.dump(ranking, f, indent=2)
    except:
        print("Erro ao salvar ranking")

def adicionar_score(pontos, nome_jogador):
    """Adiciona um novo score ao ranking com o nome do jogador"""
    ranking = carregar_ranking()
    novo_score = {
        "nome": nome_jogador if nome_jogador else "Anônimo",
        "pontos": pontos,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    ranking.append(novo_score)
    ranking.sort(key=lambda x: x["pontos"], reverse=True)
    ranking = ranking[:10]  # Manter apenas top 10
    salvar_ranking(ranking)
    return ranking

def obter_top_ranking(quantidade=10):
    """Retorna os melhores scores"""
    ranking = carregar_ranking()
    return ranking[:quantidade]

# Variáveis do jogo
pontos = 0
nome_jogador = ""
bird_x = 100
bird_y = 300
bird_vel = 0
bird_largura = 40
bird_altura = 40
gravidade = 0.5
pulo = -10
canos = []
cano_vel = -3
cano_timer = 0
dist_canos = 180
cano_largura = 60

def desenhar_bird(x, y):
    """Desenha o pássaro na tela"""
    if usar_imagem_bird:
        tela.blit(bird_img, (x, y))
    else:
        pygame.draw.rect(tela, AMARELO, (x, y, bird_largura, bird_altura))

def desenhar_cano(x, y, h):
    """Desenha um cano na tela"""
    pygame.draw.rect(tela, VERDE, (x, y, cano_largura, h))
    # Borda do cano
    pygame.draw.rect(tela, PRETO, (x, y, cano_largura, h), 2)

def reset_jogo():
    """Reinicia as variáveis do jogo"""
    global bird_y, bird_vel, pontos, canos, cano_timer
    bird_y = 300
    bird_vel = 0
    pontos = 0
    canos = []
    cano_timer = 0

def verificar_colisao(bx, by, cano_x, cano_y_superior, gap):
    """Verifica colisão entre o bird e os canos"""
    # Verifica se está na área horizontal do cano
    if bx + bird_largura > cano_x and bx < cano_x + cano_largura:
        # Verifica colisão com cano superior ou inferior
        if by < cano_y_superior or by + bird_altura > cano_y_superior + gap:
            return True
    return False

# Loop principal do jogo
while True:
    # Processar eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if evento.type == pygame.KEYDOWN:
            if estado == MENU:
                if evento.key == pygame.K_SPACE:
                    estado = CADASTRO_NOME
                    nome_jogador = ""
                elif evento.key == pygame.K_r:
                    estado = RANKING
            elif estado == CADASTRO_NOME:
                if evento.key == pygame.K_RETURN:
                    if nome_jogador.strip():
                        estado = JOGANDO
                        reset_jogo()
                    else:
                        nome_jogador = "Anônimo"
                        estado = JOGANDO
                        reset_jogo()
                elif evento.key == pygame.K_BACKSPACE:
                    nome_jogador = nome_jogador[:-1]
            elif estado == JOGANDO:
                if evento.key == pygame.K_SPACE:
                    bird_vel = pulo
                elif evento.key == pygame.K_ESCAPE:
                    estado = MENU
            elif estado == GAME_OVER:
                if evento.key == pygame.K_SPACE:
                    estado = MENU
                elif evento.key == pygame.K_r:
                    estado = CADASTRO_NOME
                    nome_jogador = ""
            elif estado == RANKING:
                if evento.key == pygame.K_ESCAPE:
                    estado = MENU
            
        # Entrada de texto para o cadastro de nome
        if estado == CADASTRO_NOME and evento.type == pygame.KEYDOWN:
            if evento.unicode.isalnum() or evento.unicode in (' ', '-', '_'):
                if len(nome_jogador) < 20:
                    nome_jogador += evento.unicode

    # Desenhar fundo
    tela.fill(AZUL)

    # === TELA DE CADASTRO DE NOME ===
    if estado == CADASTRO_NOME:
        titulo = fonte.render("DIGITE SEU NOME", True, PRETO)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 150))
        
        # Caixa de entrada
        caixa_rect = pygame.Rect(50, 250, 300, 50)
        pygame.draw.rect(tela, BRANCO, caixa_rect)
        pygame.draw.rect(tela, PRETO, caixa_rect, 3)
        
        # Texto do nome
        if nome_jogador:
            texto_nome = fonte_pequena.render(nome_jogador, True, PRETO)
        else:
            texto_nome = fonte_pequena.render("Digite aqui...", True, (150, 150, 150))
        
        tela.blit(texto_nome, (caixa_rect.x + 10, caixa_rect.y + 12))
        
        # Instruções
        instrucoes = [
            "Máximo 20 caracteres",
            "ENTER: Confirmar",
            "BACKSPACE: Apagar"
        ]
        
        for i, instr in enumerate(instrucoes):
            texto = fonte_pequena.render(instr, True, PRETO)
            tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 330 + i*30))

    # === TELA DE MENU ===
    elif estado == MENU:
        titulo = fonte.render("FLAP BALBINO", True, PRETO)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 150))
        
        # Desenhar bird de exemplo
        desenhar_bird(LARGURA//2 - bird_largura//2, 230)
        
        # Controles
        controles_titulo = fonte_pequena.render("=== CONTROLES ===", True, PRETO)
        tela.blit(controles_titulo, (LARGURA//2 - controles_titulo.get_width()//2, 300))
        
        controles = [
            "SPACE: Pular / Jogar",
            "R: Ver Ranking",
            "ESC: Voltar ao Menu",
            "",
            "Pressione SPACE para Jogar!"
        ]
        
        for i, ctrl in enumerate(controles):
            texto = fonte_pequena.render(ctrl, True, PRETO)
            tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 340 + i*30))

    # === JOGANDO ===
    elif estado == JOGANDO:
        # Física do bird
        bird_vel += gravidade
        bird_y += bird_vel
        
        # Limitar velocidade máxima de queda
        if bird_vel > 10:
            bird_vel = 10
        
        # Desenhar bird
        desenhar_bird(bird_x, bird_y)
        
        # Gerar canos
        cano_timer += 1
        if cano_timer > 90:  # Novo cano a cada 1.5 segundos
            altura_superior = random.randint(80, ALTURA - dist_canos - 80)
            canos.append([LARGURA, altura_superior])
            cano_timer = 0
        
        # Atualizar e desenhar canos
        for cano in canos[:]:
            cano[0] += cano_vel
            
            # Desenhar cano superior e inferior
            desenhar_cano(cano[0], 0, cano[1])
            desenhar_cano(cano[0], cano[1] + dist_canos, ALTURA - (cano[1] + dist_canos))
            
            # Remover canos que saíram da tela e contar pontos
            if cano[0] + cano_largura < 0:
                canos.remove(cano)
                pontos += 1
            
            # Verificar colisão
            if verificar_colisao(bird_x, bird_y, cano[0], cano[1], dist_canos):
                estado = GAME_OVER
        
        # Verificar colisão com chão e teto
        if bird_y > ALTURA - bird_altura or bird_y < 0:
            estado = GAME_OVER
        
        # Mostrar pontuação
        pontos_texto = fonte.render(f"Pontos: {pontos}", True, PRETO)
        tela.blit(pontos_texto, (10, 10))
        
        # Instruções
        instrucao = fonte_pequena.render("SPACE: Pular | ESC: Menu", True, PRETO)
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, ALTURA - 30))

    # === GAME OVER ===
    elif estado == GAME_OVER:
        # Salvar score no ranking
        adicionar_score(pontos, nome_jogador)
        
        # Obter melhor score
        top_ranking = obter_top_ranking(1)
        melhor_score = top_ranking[0]["pontos"] if top_ranking else 0
        
        # Desenhar últimos elementos do jogo
        desenhar_bird(bird_x, bird_y)
        for cano in canos:
            desenhar_cano(cano[0], 0, cano[1])
            desenhar_cano(cano[0], cano[1] + dist_canos, ALTURA - (cano[1] + dist_canos))
        
        # Painel de Game Over semi-transparente
        painel = pygame.Surface((300, 300))
        painel.set_alpha(230)
        painel.fill(BRANCO)
        tela.blit(painel, (LARGURA//2 - 150, 150))
        
        # Textos
        gameover = fonte.render("GAME OVER", True, (200, 0, 0))
        tela.blit(gameover, (LARGURA//2 - gameover.get_width()//2, 170))
        
        nome_texto = fonte_pequena.render(f"Jogador: {nome_jogador}", True, PRETO)
        tela.blit(nome_texto, (LARGURA//2 - nome_texto.get_width()//2, 220))
        
        pontos_texto = fonte.render(f"Pontos: {pontos}", True, PRETO)
        tela.blit(pontos_texto, (LARGURA//2 - pontos_texto.get_width()//2, 260))
        
        # Melhor score
        recorde_texto = fonte_pequena.render(f"Melhor: {melhor_score}", True, (0, 100, 0))
        tela.blit(recorde_texto, (LARGURA//2 - recorde_texto.get_width()//2, 280))
        
        opcoes = [
            "SPACE: Menu",
            "R: Novamente"
        ]
        
        for i, opcao in enumerate(opcoes):
            texto = fonte_pequena.render(opcao, True, PRETO)
            tela.blit(texto, (LARGURA//2 - texto.get_width()//2, 320 + i*25))

    # === RANKING ===
    elif estado == RANKING:
        ranking = obter_top_ranking(10)
        
        titulo = fonte.render("RANKING TOP 10", True, PRETO)
        tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 20))
        
        if ranking:
            # Desenhar ranking
            for i, score in enumerate(ranking):
                texto = fonte_pequena.render(
                    f"{i+1}. {score['nome']} - {score['pontos']} pts", 
                    True, 
                    PRETO
                )
                tela.blit(texto, (15, 70 + i*26))
        else:
            sem_ranking = fonte_pequena.render("Nenhum score ainda", True, PRETO)
            tela.blit(sem_ranking, (LARGURA//2 - sem_ranking.get_width()//2, 150))
        
        instrucao = fonte_pequena.render("ESC: Voltar ao Menu", True, PRETO)
        tela.blit(instrucao, (LARGURA//2 - instrucao.get_width()//2, ALTURA - 40))

    # Atualizar tela
    pygame.display.flip()
    relogio.tick(60)  # 60 FPS
