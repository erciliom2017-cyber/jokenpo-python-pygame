import pygame

from jogada import Jogada
from jogador import Jogador
from jogo import Jogo


WIDTH, HEIGHT = 960, 640
BG = (8, 11, 28)
PANEL = (16, 23, 48)
CYAN = (48, 235, 255)
PINK = (255, 54, 190)
WHITE = (235, 245, 255)
MUTED = (150, 171, 198)
GREEN = (111, 255, 165)
YELLOW = (255, 222, 90)


def draw_text(screen, text, font, color, center):
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=center))


def draw_button(screen, rect, label, font, color, mouse):
    hovered = rect.collidepoint(mouse)
    pygame.draw.rect(screen, PANEL, rect, border_radius=9)
    pygame.draw.rect(screen, color, rect, 3 if hovered else 2, border_radius=9)
    draw_text(screen, label, font, WHITE if hovered else color, rect.center)


def make_background():
    surface = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        shade = y / HEIGHT
        pygame.draw.line(
            surface,
            (8 + int(shade * 5), 11 + int(shade * 5), 28 + int(shade * 18)),
            (0, y),
            (WIDTH, y),
        )

    buildings = [
        (0, 270, 90, 120), (76, 220, 100, 170), (170, 300, 75, 90),
        (235, 245, 85, 145), (690, 250, 85, 140), (770, 205, 105, 185),
        (865, 285, 95, 105),
    ]
    for x, y, width, height in buildings:
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(surface, (13, 19, 42), rect)
        pygame.draw.line(surface, CYAN, rect.topleft, rect.bottomleft, 2)
        for window_y in range(y + 15, y + height - 5, 22):
            pygame.draw.line(surface, (48, 65, 105), (x + 12, window_y), (x + width - 12, window_y), 2)

    horizon = 390
    pygame.draw.line(surface, PINK, (0, horizon), (WIDTH, horizon), 2)
    for x in range(-400, WIDTH + 500, 100):
        pygame.draw.line(surface, (34, 49, 88), (WIDTH // 2, horizon), (x, HEIGHT))
    for index in range(1, 10):
        y = horizon + int((index / 9) ** 2 * (HEIGHT - horizon))
        pygame.draw.line(surface, (34, 49, 88), (0, y), (WIDTH, y))
    return surface


def run_game():
    pygame.init()
    pygame.display.set_caption("JOKENPO // NEON - CYBERPUNK ARENA 2077")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    background = make_background()

    title_font = pygame.font.SysFont("consolas", 44, bold=True)
    heading_font = pygame.font.SysFont("consolas", 27, bold=True)
    text_font = pygame.font.SysFont("consolas", 22)
    option_font = pygame.font.SysFont("consolas", 25, bold=True)
    small_font = pygame.font.SysFont("consolas", 16)

    name_box = pygame.Rect(230, 315, 500, 58)
    start_button = pygame.Rect(330, 450, 300, 58)
    choices = [
        (pygame.Rect(85, 350, 235, 120), Jogada.PEDRA, "1  //  PEDRA"),
        (pygame.Rect(362, 350, 235, 120), Jogada.PAPEL, "2  //  PAPEL"),
        (pygame.Rect(640, 350, 235, 120), Jogada.TESOURA, "3  //  TESOURA"),
    ]
    next_button = pygame.Rect(330, 510, 300, 56)
    replay_button = pygame.Rect(205, 475, 250, 56)
    quit_button = pygame.Rect(505, 475, 250, 56)

    state, name, running = "name", "", True
    player = computer = game = None
    round_number = 1
    player_move = computer_move = result = None

    def start_game():
        nonlocal player, computer, game, round_number
        nonlocal player_move, computer_move, result, state
        player = Jogador(name.strip() or "Jogador 1")
        computer = Jogador("Maquina")
        game = Jogo(player, computer)
        round_number = 1
        player_move = computer_move = result = None
        state = "playing"

    def play_round(move):
        nonlocal player_move, computer_move, result
        player_move = move
        computer_move = computer.escolher_jogada()
        result = game.jogar(player_move, computer_move)

    def next_round():
        nonlocal round_number, player_move, computer_move, result, state
        if round_number == 3:
            state = "finished"
        else:
            round_number += 1
            player_move = computer_move = result = None

    while running:
        mouse = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif state == "name":
                    if event.key == pygame.K_RETURN:
                        start_game()
                    elif event.key == pygame.K_BACKSPACE:
                        name = name[:-1]
                    elif event.unicode.isprintable() and len(name) < 20:
                        name += event.unicode
                elif state == "playing":
                    if result is not None:
                        if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                            next_round()
                    else:
                        key_moves = {
                            pygame.K_1: Jogada.PEDRA,
                            pygame.K_2: Jogada.PAPEL,
                            pygame.K_3: Jogada.TESOURA,
                        }
                        if event.key in key_moves:
                            play_round(key_moves[event.key])
                elif state == "finished" and event.key == pygame.K_RETURN:
                    start_game()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "name" and start_button.collidepoint(event.pos):
                    start_game()
                elif state == "playing":
                    if result is not None and next_button.collidepoint(event.pos):
                        next_round()
                    elif result is None:
                        for rect, move, _ in choices:
                            if rect.collidepoint(event.pos):
                                play_round(move)
                                break
                elif state == "finished":
                    if replay_button.collidepoint(event.pos):
                        start_game()
                    elif quit_button.collidepoint(event.pos):
                        running = False

        screen.blit(background, (0, 0))
        if state == "name":
            center = WIDTH // 2
            draw_text(screen, "JOKENPO // NEON", title_font, CYAN, (center, 95))
            draw_text(screen, "CYBERPUNK ARENA 2077", heading_font, PINK, (center, 150))
            draw_text(screen, "DIGITE SEU NOME, JOGADOR", text_font, WHITE, (center, 260))
            pygame.draw.rect(screen, PANEL, name_box, border_radius=8)
            pygame.draw.rect(screen, CYAN, name_box, 2, border_radius=8)
            draw_text(screen, name or "Digite seu nome...", text_font,
                      WHITE if name else MUTED, name_box.center)
            draw_button(screen, start_button, "INICIAR", heading_font, PINK, mouse)
            draw_text(screen, "PRESSIONE ENTER PARA CONTINUAR", small_font, CYAN, (center, 555))

        elif state == "playing":
            center = WIDTH // 2
            draw_text(screen, "CYBERPUNK ARENA // 2077", heading_font, CYAN, (center, 42))
            draw_text(screen, f"RODADA {round_number} DE 3", text_font, PINK, (center, 82))
            pygame.draw.rect(screen, PANEL, (75, 112, 810, 64), border_radius=8)
            draw_text(screen, f"{player.nome}: {player.obter_pontuacao()}",
                      text_font, CYAN, (285, 144))
            draw_text(screen, "VS", heading_font, PINK, (center, 144))
            draw_text(screen, f"MAQUINA: {computer.obter_pontuacao()}",
                      text_font, CYAN, (675, 144))

            if result is None:
                draw_text(screen, "ESCOLHA SEU MOVIMENTO", heading_font, WHITE, (center, 260))
                for rect, _, label in choices:
                    draw_button(screen, rect, label, option_font, CYAN, mouse)
                draw_text(screen, "CLIQUE OU USE AS TECLAS 1, 2, 3", small_font, MUTED, (center, 520))
            else:
                draw_text(
                    screen,
                    f"{player_move.name.capitalize()}  VS  {computer_move.name.capitalize()}",
                    heading_font,
                    WHITE,
                    (center, 270),
                )
                if result == "Empate!":
                    result_color = YELLOW
                elif player.nome in result:
                    result_color = GREEN
                else:
                    result_color = PINK
                draw_text(screen, result, heading_font, result_color, (center, 330))
                label = "VER RESULTADO FINAL" if round_number == 3 else "PROXIMA RODADA"
                draw_button(screen, next_button, label, small_font, PINK, mouse)
                draw_text(screen, "ENTER PARA CONTINUAR", small_font, MUTED, (center, 600))

        else:
            center = WIDTH // 2
            player_score = player.obter_pontuacao()
            computer_score = computer.obter_pontuacao()
            draw_text(screen, "FIM DE JOGO", title_font, PINK, (center, 115))
            if player_score > computer_score:
                winner, winner_color = f"VENCEDOR: {player.nome}", GREEN
            elif computer_score > player_score:
                winner, winner_color = "VENCEDORA: MAQUINA", PINK
            else:
                winner, winner_color = "A PARTIDA TERMINOU EMPATADA", YELLOW
            draw_text(screen, winner, heading_font, winner_color, (center, 225))
            draw_text(screen, f"{player.nome}  {player_score}  X  {computer_score}  MAQUINA",
                      text_font, WHITE, (center, 300))
            draw_button(screen, replay_button, "JOGAR NOVAMENTE", small_font, CYAN, mouse)
            draw_button(screen, quit_button, "SAIR", small_font, PINK, mouse)
            draw_text(screen, "ENTER PARA JOGAR NOVAMENTE  //  ESC PARA SAIR",
                      small_font, MUTED, (center, 575))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    run_game()
