import socket

from colorama import init, Fore, Style
init()

s = socket.socket()
print("Criado o socket\n")

s.connect(("127.0.0.1", 32547))
print("Conexão criada\n")

# s.sendall(b"Oi, tudo bem?") Mensagem Única
# print("Mensagem enviada")

while True:
    mensagem = input("Mensagem: ")
    response = mensagem.encode()
    s.sendall(response)
    print(Fore.LIGHTGREEN_EX + "Mensagem Enviada ✅" + Style.RESET_ALL + "\n")

