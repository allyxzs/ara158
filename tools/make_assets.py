"""Gera assets/print.png e assets/demo.gif (PIL) refletindo a UI azul/vidro."""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(__file__), "..", "assets")
FUNDO, VIDRO, NEON, TEXTO, SUAVE = (4, 16, 31), (10, 42, 66), (56, 189, 248), (224, 242, 254), (147, 197, 253)


def fonte(tamanho, negrito=False):
    candidatos = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrito else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for caminho in candidatos:
        if os.path.exists(caminho):
            return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def base():
    img = Image.new("RGB", (1200, 675), FUNDO)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([760, -260, 1420, 300], fill=(12, 74, 110, 160))
    d.ellipse([-220, 380, 340, 820], fill=(8, 47, 73, 150))
    return img, d


def cartao(d, caixa, raio=26):
    d.rounded_rectangle(caixa, raio, fill=VIDRO + (215,), outline=NEON + (110,), width=2)


def mao(d, x, y, escala=1.0, cor=NEON):
    for i, h in enumerate([86, 108, 96, 74]):
        fx = x + i * 27 * escala
        d.rounded_rectangle([fx, y + (108 - h) * escala, fx + 19 * escala, y + 120 * escala], 8 * escala, fill=cor)
    d.rounded_rectangle([x - 8 * escala, y + 108 * escala, x + 112 * escala, y + 196 * escala], 26 * escala, fill=cor)
    d.rounded_rectangle([x + 96 * escala, y + 128 * escala, x + 158 * escala, y + 160 * escala], 15 * escala, fill=cor)


def print_png():
    img, d = base()
    for i, rotulo in enumerate(["ARA 158 · Libras Essencial", "Alfabeto manual", "Sinais do dia a dia"]):
        x = 48 + i * 300
        d.rounded_rectangle([x, 36, x + 272, 78], 21, fill=(56, 189, 248, 40), outline=NEON + (130,))
        d.text((x + 22, 47), rotulo, font=fonte(19, i == 0), fill=TEXTO)
    cartao(d, [48, 108, 730, 430])
    d.text((84, 140), "Conversar com as", font=fonte(54, True), fill=TEXTO)
    d.text((84, 202), "mãos,", font=fonte(54, True), fill=NEON)
    d.text((84, 264), "começar pelo essencial.", font=fonte(40, True), fill=TEXTO)
    d.text((84, 330), "26 letras · 30 sinais · 0 dados na nuvem", font=fonte(23), fill=SUAVE)
    cartao(d, [758, 108, 1152, 430])
    d.ellipse([828, 140, 1082, 394], outline=NEON + (120,), width=3)
    mao(d, 872, 168, 1.05)
    letras = "ABCDEFGHIJKL"
    for i, letra in enumerate(letras):
        x = 48 + i * 92
        cartao(d, [x, 466, x + 80, 566], 18)
        d.text((x + 24, 488), letra, font=fonte(42, True), fill=NEON)
    d.rounded_rectangle([48, 592, 1152, 640], 16, fill=(245, 158, 11, 36), outline=(245, 158, 11, 160))
    d.text((72, 604), "Confira cada sinal com a comunidade surda — descrição não substitui convivência.",
           font=fonte(21), fill=(253, 230, 138))
    img.save(os.path.join(RAIZ, "print.png"))


def demo_gif():
    quadros = []
    palavra = "LIBRAS"
    for passo in range(len(palavra) + 2):
        img, d = base()
        cartao(d, [70, 60, 1130, 615])
        d.text((110, 96), "Soletrando no alfabeto manual", font=fonte(38, True), fill=TEXTO)
        mao(d, 150, 210, 1.5)
        for i, letra in enumerate(palavra):
            x = 470 + i * 104
            ativa = i < passo
            d.rounded_rectangle([x, 250, x + 88, 356], 20,
                                fill=(56, 189, 248, 70) if ativa else VIDRO + (200,),
                                outline=NEON + (200 if ativa else 80,), width=3 if ativa else 2)
            d.text((x + 26, 276), letra, font=fonte(52, True), fill=NEON if ativa else SUAVE)
        d.text((470, 410), palavra[:passo] or "…", font=fonte(44, True), fill=TEXTO)
        d.text((110, 540), "ARA 158 · Libras Essencial · local e privado", font=fonte(24), fill=SUAVE)
        quadros.append(img)
    quadros[0].save(os.path.join(RAIZ, "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=650, loop=0)


if __name__ == "__main__":
    os.makedirs(RAIZ, exist_ok=True)
    print_png()
    demo_gif()
    print("assets gerados: print.png, demo.gif")
