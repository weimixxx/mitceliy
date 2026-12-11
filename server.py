import socket, time, pygame
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import sessionmaker



engine  = create_engine("postgresql+psycopg2://postgres:1234@localhost/lesson")
Session = sessionmaker(bind=engine)
Base = declarative_base()
s = Session()

def fing(vectr: str):
    first = vectr.find("<")
    second = vectr.find(">")

    if first < second and first >=0:
        result = vectr[first + 1:second]
        result = result.split(",")
        result = list(map(float, result))
        return result
    return ""

def change_speed(self, vectr):
    vectr = fing(vectr)
    if vectr[0] == 0 and vectr[1] == 0:
        self.speed_x = окей

class Player(Base):
    __tablename__ = "players"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(300))
    address =Column(String(150))
    x = Column(Integer, default=500)
    y = Column(Integer, default=500)
    size = Column(Integer, default=50)
    errors = Column(Integer, default=0)
    abs_speed = Column(Integer, default=2)
    speed_x = Column(Integer, default=2)
    speed_y = Column(Integer, default=2)

    def __init__(self, name, address):
        self.name = name
        self.address = address

class LocalPlayer:
    def __init__(self, id, name, sock, addr):
        self.id = id
        self.db: Player | None = s.get(Player, self.id)
        self.sock = sock
        self.name = name
        self.address = addr
        self.x = 500
        self.y = 500
        self.size = 50
        self.errors = 0
        self.abs_speed = 1
        self.speed_x = 0
        self.speed_y = 0
    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

    def change_speed(self, vectr):
        vectr = fing(vectr)
        if vectr[0] == 0 and vectr[1] == 0:
            self.speed_x = self.speed_y = 0
        else:
            vectr = vectr[0] * self.abs_speed, vectr[1] * self.abs_speed
            self.speed_x = vectr[0]
            self.speed_y = vectr[1]

Base.metadata.create_all(bind=engine)

pygame.init()
WIDTH_ROOM,HEIGHT_ROOM = 4000, 4000
WIDTH_SERVER,HEIGHT_SERVER = 300, 300
FPS = 100
maim_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH_SERVER,HEIGHT_SERVER))

pygame.display.set_caption("Сервер")



maim_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
maim_socket.bind(("localhost", 10001))
maim_socket.setblocking(False)
maim_socket.listen(5)
print(maim_socket)

players = {}
server_works = True
while server_works:
    clock.tick(FPS)
    try:
        new_socket, addr = maim_socket.accept()
        new_socket.setblocking(False)
        print("у аппарата", addr)
        player = Player("name", addr)
        s.merge(player)
        s.commit()
        addr = f'({addr[0]},{addr[1]})'
        data = s.query(Player).filter(Player.address == addr)
        for user in data:
            player = LocalPlayer(user.id, "name", new_socket, addr)
            players[user.id] = player



    except BlockingIOError:
        pass

    for id in list(players):
        try:
            data = players[id].sock.recv(1024).decode()
            print("получил", data)
            players[id].change_speed(data)
        except:
            pass

    for id in list(players):
        try:
            players[id].sock.send("Travis Goustaf".encode())
        except:
            players[id].sock.close()
            del players[id]
            s.query(Player).filter(Player.id == id).delete()
            s.commit()
            print("СОкет клоусед")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            server_works = False
    screen.fill('black')
    for id in players:
        player = players[id]
        x = player.x * WIDTH_SERVER // WIDTH_ROOM
        y = player.y * HEIGHT_SERVER // HEIGHT_ROOM
        size = player.size * WIDTH_SERVER // WIDTH_ROOM
        pygame.draw.circle(screen, 'yellow2', (x , y), size)
        pygame.display.update()

    for id in list(players):
        player = players[id]
        players[id].update()
pygame.quit()
maim_socket.close()
s.query(Player).delete()
s.commit()