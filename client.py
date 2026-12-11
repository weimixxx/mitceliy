import socket, pygame, math
import tkinter as tk
from tkinter import ttk
import tkinter.messagebox


name = ""
color = ""

root = tk.Tk()
root.title("логин")
root.geometry("300x200")

style = ttk.Style()
style.theme_use('default')

name_label = tk.Label(root, text='Введи своё именное призвание')
name_label.pack()
row = tk.Entry(root, width=30, justify='center')
row.pack()
color_label = tk.Label(root, text="выбери текст:")
color_label.pack()
colors = ['Maroon', 'DarkRed', 'FireBrick', 'Red', 'Salmon', 'Tomato', 'Coral',
         'OrangeRed', 'Chocolate', 'SandyBrown', 'DarkOrange', 'Orange',
         'DarkGoldenrod', 'Goldenrod', 'Gold', 'Olive', 'Yellow', 'YellowGreen',
         'GreenYellow', 'Chartreuse', 'LawnGreen', 'Green', 'Lime', 'Lime Green',
         'SpringGreen', 'MediumSpringGreen', 'Turquoise', 'LightSeaGreen',
         'MediumTurquoise', 'Teal', 'DarkCyan', 'Aqua', 'Cyan', 'Dark Turquoise',
         'DeepSkyBlue', 'DodgerBlue', 'RoyalBlue', 'Navy', 'DarkBlue', 'MediumBlue']
combo = ttk.Combobox(root, values=colors, textvariable=color)
combo.bind("<<ComboboxSelected>>", scroll)
combo.pack()
name_btn= tk.Button(root, text="Зайти в игру", command=login)
name_btn.pack()
root.mainloop()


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
