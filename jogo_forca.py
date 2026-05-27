# ==========================================
# Jogo da Forca Simplificado
# ==========================================

# Importação da biblioteca responsável
# pelo sorteio aleatório de palavras
import random


def iniciar_jogo():
    """
    Inicializa o jogo da forca.

    Retorna:
        palavra_secreta (str): Palavra sorteada aleatoriamente.
        palavra_oculta (list): Lista com os caracteres ocultos.
        letras_tentadas (set): Conjunto de letras já utilizadas.
        tentativas (int): Quantidade máxima de tentativas.
    """

    # lista de palavra disponíveis no jogo
    lista_palavras = [
        "PYTHON",
        "PROGRAMACAO",
        "ALGORITMO",
        "COMPUTADOR",
        "DESENVOLVIMENTO",
    ]

    # Sorteio da palavra secreta
    palavra_secreta = random.choice(lista_palavras)

    # Lista que representa a palavra escondida
    palavra_oculta = ["_"] * len(palavra_secreta)

    # Utilizamos um conjunto (set) para armazenar
    # as letras tentadas porque conjuntos não permitem
    # elementos duplicados, evitando repetição de letras.
    letras_tentadas = set()

    # Número máximo de tentativas
    tentativas = 6

    return palavra_secreta, palavra_oculta, letras_tentadas, tentativas


def processar_tentativas(letra, palavra_secreta, palavra_oculta):
    """
    Processa a letra digitada pelo jogador.

    Argumentos:
        letra (str): Letra informada pelo jogador.
        palavra_secreta (str): Palavra correta do jogo.
        palavra_oculta (list): Estado atual da palavra descoberta.

    Retorna:
        bool: True se a letra existir na palavra.
              False caso contrário.
    """

    # Verifica se a letra existe na palavra secreta
    if letra in palavra_secreta:

        # Atualiza as posições corretas da palavra
        for indice, caractere in enumerate(palavra_secreta):

            if caractere == letra:
                palavra_oculta[indice] = letra
        return True
    return False


# Inicialização do jogo
palavra_secreta, palavra_oculta, letras_tentadas, tentativas = iniciar_jogo()

print('=================================')
print('JOGO DA FORCA')
print('=================================')

# Laço principal do jogo
while tentativas > 0 and '_' in palavra_oculta:
    
    # Exibe o estado atual da palavra
    print('\nPalavra:', ''.join(palavra_oculta))
    
    # Exibe as letras já tentadas
    print('Letras tentadas:', letras_tentadas)
    
    # Exibe tentativas restantes
    print(f'Tentativas restantes: {tentativas}')
    
    # Solicita uma nova letra ao jogador
    letra = input('Digite uma letra: ').upper()
    
    # Verifica se a letra já foi utilizada
    if letra in letras_tentadas:
        print('Você já tentou essa letra.')
    else:
        
        # Adiciona a letra ao conjunto de tentativas
        letras_tentadas.add(letra)
        
        # Processa a tentativa
        acertou = processar_tentativas(
            letra,
            palavra_secreta,
            palavra_oculta
        )
        
        # Feedback ao jogador
        if acertou:
            print('Letra correta!')
        else:
            print('Letra incorreta!')
            tentativas -= 1

# Verificação final do resultado
if '_' not in palavra_oculta:
    print('\nParabéns! Você venceu')
    print(f'A palavra era: {palavra_secreta}')
else:
    print('\nFim de jogo!')
    print(f'A palavra era: {palavra_secreta}')
    
