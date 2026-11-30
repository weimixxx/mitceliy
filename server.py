import socket, time

maim_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

maim_socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
maim_socket.bind(("localhost", 10001))
maim_socket.setblocking(False)
maim_socket.listen(5)
print(maim_socket)

players = []
while True:
    try:
        new_socket, addr = maim_socket.accept()
        new_socket.setblocking(False)
        print("у аппарата", addr)
        players.append(new_socket)

    except BlockingIOError:
        pass

    for sock in players:
        try:
            data = sock.recv(1024).decode()
            print("получил", data)
        except:
            pass
    for sock in players:
        try:
            sock.send("Travis Goustaf".encode())
        except:
            players.remove(sock)
            sock.close()
            print("СОкет клоусед")

    time.sleep(1)