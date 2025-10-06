
# ================================================
# 🚀 IMPACTOR-2025 – VERSÃO 2.4
# SPACE APPS 2025 – DADOS CIENTÍFICOS SIMULADOS
# ================================================
import numpy as np
import cv2

# ======== DADOS DO ASTEROIDE IMPACTOR-2025 (SIMULAÇÃO BASE NASA NEO) ========
diametro = 8.2  # metros, baseado em asteroide real 2008 TC3
velocidade = 17.1  # km/s (velocidade média de NEOs)
densidade = 3500  # kg/m³ (rocha típica)

# ======== CÁLCULOS CIENTÍFICOS ========
raio_m = diametro / 2
volume = (4/3) * np.pi * (raio_m**3)
massa = densidade * volume
energia = 0.5 * massa * (velocidade * 1000)**2  # Joules
energia_tnt = energia / 4.184e9  # toneladas de TNT
cratera = 1.161 * (energia**(1/3.4))  # estimativa cratera

# ======== CONFIGURAÇÃO DO VÍDEO ========
largura, altura = 1280, 720
duracao = 25  # segundos
fps = 60
total_frames = duracao * fps

# ======== CRIAR VIDEO COM CODEC MP4V ========
video = cv2.VideoWriter(
    "impactor_2025_final2.4.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    fps,
    (largura, altura)
)

# ======== ANIMAÇÃO ========
for i in range(total_frames):
    frame = np.zeros((altura, largura, 3), dtype=np.uint8)

    # Fundo estrelado
    for _ in range(60):
        sx = np.random.randint(0, largura)
        sy = np.random.randint(0, altura)
        cv2.circle(frame, (sx, sy), 1, (255, 255, 255), -1)

    # Asteroide
    x = int(largura * i / total_frames)
    y = int(altura / 2 + 120 * np.sin(i / 15))
    cv2.circle(frame, (x, y), 40, (0, 255, 0), -1)
    cv2.circle(frame, (x, y), 50 + int(5*np.sin(i/5)), (0, 200, 0), 2)

    # Rastro vermelho pulsante
    thickness = 3 + int(2 * np.sin(i / 5))
    cv2.line(frame, (0, y), (x, y), (0, 0, 255), thickness)

    # Contagem regressiva primeiros 3s
    if i < 3*fps:
        count = 3 - i//fps
        cv2.putText(frame, f"{count}", (largura//2 - 40, altura//2),
                    cv2.FONT_HERSHEY_SIMPLEX, 4, (0, 255, 255), 5)

    # Título piscando primeiros 3s
    top_text = "Impactor-2025 | Loucuras de Meteoros - Space Apps 2025"
    if i < 3*fps:
        if i % 10 < 5:
            cv2.putText(frame, top_text, (40, 80), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 3)

    # Legendas PT/EN educativas
    texto_pt = f"Cratera Estimada: {cratera:,.1f} m"
    texto_en = f"Estimated Crater: {cratera:,.1f} m"
    cv2.putText(frame, texto_pt, (50, 670), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
    cv2.putText(frame, texto_en, (800, 670), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)

    # Dados científicos adicionais
    massa_text = f"Massa: {massa:,.0f} kg"
    energia_text = f"Energia: {energia_tnt:,.2f} t TNT"
    volume_text = f"Volume: {volume:,.2f} m³"
    densidade_text = f"Densidade: {densidade} kg/m³"
    velocidade_text = f"Velocidade: {velocidade} km/s"
    diametro_text = f"Diâmetro: {diametro} m"

    # Lado esquerdo
    cv2.putText(frame, massa_text, (50, 500), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (200, 200, 0), 2)
    cv2.putText(frame, energia_text, (50, 530), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (200, 200, 0), 2)
    cv2.putText(frame, volume_text, (50, 560), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (200, 200, 0), 2)
    cv2.putText(frame, densidade_text, (50, 590), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (200, 200, 0), 2)

    # Lado direito
    cv2.putText(frame, velocidade_text, (700, 500), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 200, 255), 2)
    cv2.putText(frame, diametro_text, (700, 530), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 200, 255), 2)

    # Rodapé
    credit_text = "Space Apps 2025 (NEO) — sem endosso"
    cv2.putText(frame, credit_text, (50, altura - 30), cv2.FONT_

