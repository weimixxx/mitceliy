import socket, pygame, math

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
sock.connect(("localhost", 10001))

pygame.init()

WIDTH = 800
HEIGHT = 600
cc = (WIDTH // 2, HEIGHT // 2)
old = (0,0)
radius = 50

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Бактерий")

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if pygame.mouse.get_focused():
            pos = pygame.mouse.get_pos()
            vectr = pos[0] - cc[0], pos[1] - cc[1]
            lenv = math.sqrt(vectr[0] ** 2 + vectr[1] ** 2)
            vectr = vectr[0] / lenv, vectr[1] / lenv

            if lenv <= radius:
                vectr = 0, 0

            if vectr != old:
                old = vectr
                msg = f"<{vectr[0]},{vectr[1]}>"
                sock.send(msg.encode())

    screen.fill("gray")
    pygame.draw.circle(screen, (255, 0, 0), cc, radius)
    pygame.display.update()


    data = sock.recv(1024).decode()
    print("Спасибо, хорошо", data)


pygame.quit()


