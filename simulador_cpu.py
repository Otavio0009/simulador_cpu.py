# Fiz com auxílio do chatgpt para fazer o trblalho, amaior parte do programa foi feito com chatgpt, aparte que eu consegui fazer com pouca ajuda do chatgpt foi a parte da linha 40 para baixo
# simulador_cpu.py

# Registradores
registradores = {
    "R0": 0,
    "R1": 0,
    "R2": 0,
    "PC": 0
}

# Memória (tamanho 256 posições, inicializadas com 0)
memoria = [0] * 256

# Programa carregado
programa = []

def carregar_programa(nome_arquivo):
    global programa
    with open(nome_arquivo, 'r') as f:
        programa = [linha.strip() for linha in f if linha.strip()]

def mostrar_estado():
    print("\n== ESTADO DOS REGISTRADORES ==")
    for reg in ["R0", "R1", "R2", "PC"]:
        print(f"{reg}: {registradores[reg]}")
    print("== MEMÓRIA (0-9) ==")
    for i in range(10):
        print(f"Mem[{i}]: {memoria[i]}")
    print("==============================")

def executar_programa():
    while registradores["PC"] < len(programa):
        instrucao = programa[registradores["PC"]]
        print(f"\nExecutando: {instrucao}")
        executar_instrucao(instrucao)
        mostrar_estado()
        registradores["PC"] += 1

def executar_instrucao(instrucao):
    partes = instrucao.split()
    op = partes[0]

    if op == "LOAD":
        reg = partes[1].replace(",", "")
        addr = int(partes[2])
        registradores[reg] = memoria[addr]

    elif op == "STORE":
        reg = partes[1].replace(",", "")
        addr = int(partes[2])
        memoria[addr] = registradores[reg]

    elif op == "ADD":
        reg1 = partes[1].replace(",", "")
        reg2 = partes[2]
        registradores[reg1] += registradores[reg2]

    elif op == "JMP":
        addr = int(partes[1])
        registradores["PC"] = addr - 1  # -1 para compensar o incremento do PC no loop principal

    else:
        print(f"Instrução desconhecida: {op}")

if __name__ == "__main__":
    nome_arquivo = input("Digite o nome do arquivo do programa (python simulador_cpu.py): ")
    carregar_programa(nome_arquivo)
    executar_programa()