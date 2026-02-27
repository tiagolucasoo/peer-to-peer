import socket
from colorama import init, Fore, Style
init()

s = socket.socket()
s.bind(("127.0.0.1", 32547))
print("Associado ao endereço")

s.listen(5)

con, addr = s.accept()
print("Conectado a ", addr, "\n")
# print(con.recv(1024)) Mensagem Única

while True:
    data = con.recv(1024)
    if not data:
        break
    mensagem = Fore.WHITE + "Recebido: "
    response = Fore.YELLOW + data.decode()
    print(mensagem + response + Style.RESET_ALL)