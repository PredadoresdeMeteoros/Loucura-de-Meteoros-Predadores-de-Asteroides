import pygame
import cv2
import numpy as np

# --- CONFIGURAÇÃO RÁPIDA ---
WIDTH, HEIGHT = 640, 480
FPS = 30
DURATION = 20  # segundos
TOTAL_FRAMES = FPS * DURATION
VIDEO_NAME = 'asteroid_test.mp4'

# Inicializa pygame
pygame.init()
screen = pygame.Surface((WIDTH, HEIGHT))

# Inicializa OpenCV
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video_writer = cv2.VideoWriter(VIDEO_NAME, fourcc, FPS, (WIDTH, HEIGHT))

# Planeta e asteroide
planet_pos = np.array([WIDTH//2, HEIGHT//2])
planet_radius = 50
asteroid_pos = np.array([50.0, 50.0])
asteroid_vel = (planet_pos - asteroid_pos) / TOTAL_FRAMES  # move suavemente

trail_positions = []

# Fundo de estrelas
stars = [(np.random.randint(0, WIDTH), np.random.randint(0, HEIGHT)) for _ in range(50)]

# --- LOOP PRINCIPAL ---
for frame in range(TOTAL_FRAMES):
    asteroid_pos += asteroid_vel
    trail_positions.append(asteroid_pos.copy())
    if len(trail_positions) > 30:
        trail_positions.pop(0)

    # Fundo
    screen.fill((0, 0, 0))
    for x, y in stars:
        pygame.draw.circle(screen, (255, 255, 255), (x, y), 2)

    # Planeta
    pygame.draw.circle(screen, (0, 100, 255), planet_pos.astype(int), planet_radius)

    # Trilho do asteroide
    if len(trail_positions) > 1:
        pygame.draw.lines(screen, (255, 255, 0), False, [tuple(p.astype(int)) for p in trail_positions], 3)

    # Asteroide
    pygame.draw.circle(screen, (200, 200, 200), asteroid_pos.astype(int), 10)

    # Converter para OpenCV e salvar
    frame_array = pygame.surfarray.array3d(screen)
    frame_array = np.rot90(frame_array)
    frame_array = cv2.cvtColor(frame_array, cv2.COLOR_RGB2BGR)
    video_writer.write(frame_array)

video_writer.release()
pygame.quit()
print("✅ Vídeo de 20 segundos gerado:", VIDEO_NAME)

