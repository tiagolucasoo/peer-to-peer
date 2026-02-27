import socket
import threading
import sys
from colorama import init, Fore, Style

init()

PORT = 32547
clientes = []

def receber_mensagens(sock, is_server=False):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            
            print(Fore.WHITE + "\nRecebido: " + Fore.YELLOW + data.decode() + Style.RESET_ALL)
            print("Mensagem: ", end="", flush=True)

            if is_server:
                broadcast(data, remetente=sock)

        except Exception:
            break
            
    if is_server and sock in clientes:
        clientes.remove(sock)
    sock.close()

def broadcast(mensagem, remetente=None):
    for cliente in clientes:
        if cliente != remetente:
            try:
                cliente.sendall(mensagem)
            except:
                clientes.remove(cliente)

def enviar_mensagens(sock, is_server=False):
    while True:
        try:
            msg = input("Mensagem: ")
            if msg.strip().lower() == 'sair':
                sys.exit(0)
            
            data = msg.encode()
            if is_server:
                broadcast(data)
            else:
                sock.sendall(data)
                
            print(Fore.LIGHTGREEN_EX + "Mensagem Enviada ✅" + Style.RESET_ALL)
        except Exception:
            sys.exit(1)

def iniciar_servidor(host):
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, PORT))
    s.listen(5)
    print(Fore.CYAN + f"Servidor rodando em {host}:{PORT}..." + Style.RESET_ALL)

    threading.Thread(target=enviar_mensagens, args=(s, True), daemon=True).start()

    while True: 
        con, addr = s.accept()
        print(Fore.GREEN + f"\n[+] Nova conexão de {addr}" + Style.RESET_ALL)
        print("Mensagem: ", end="", flush=True)
        clientes.append(con)
        
        threading.Thread(target=receber_mensagens, args=(con, True), daemon=True).start()

def iniciar_cliente(host):
    s = socket.socket()
    print(Fore.CYAN + f"Conectando a {host}:{PORT}..." + Style.RESET_ALL)
    try:
        s.connect((host, PORT))
        print(Fore.GREEN + "Conectado!\n" + Style.RESET_ALL)
        
        threading.Thread(target=receber_mensagens, args=(s, False), daemon=True).start()
        enviar_mensagens(s, False)
        
    except ConnectionRefusedError:
        print(Fore.RED + "[!] Servidor não encontrado." + Style.RESET_ALL)

if __name__ == "__main__":
    print(Fore.MAGENTA + "=== CHAT TCP MULTI-CLIENTE ===" + Style.RESET_ALL)
    opcao = input("1 - Servidor\n2 - Cliente\nEscolha: ")
    
    host_input = input("Digite o IP: ")
    
    if opcao == '1':
        iniciar_servidor(host_input)
    elif opcao == '2':
        iniciar_cliente(host_input)