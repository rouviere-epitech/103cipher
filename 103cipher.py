import sys
import math

def get_message(string:str):
    cote = math.sqrt(len(string))
    if cote != int(cote):
        cote+=1
    cote = int(cote)
    array = [[0 for _ in range(cote)] for _ in range(cote)]
    x = 0
    y = 0
    for i in range(len(string)):
        array[x][y] = ord(string[i])
        y += 1
        if y >= cote:
            x += 1
            y = 0
    print("Encrypted message:")
    return array

def get_key(string:str):
    cote = math.sqrt(len(string))
    if cote != int(cote):
        cote+=1
    cote = int(cote)
    array = [[0 for _ in range(cote)] for _ in range(cote)]
    x = 0
    y = 0
    for i in range(len(string)):
        array[x][y] = ord(string[i])
        y += 1
        if y >= cote:
            x += 1
            y = 0
    print("Key matrix:")
    return array

def usage(flag:str):
    if flag == "-h":
        with open('usage.txt', 'r') as f:
            print(f.read())
        return 1
    return 0

def print_matrice(array:list):
    cote = len(array)
    for a in range(cote):
        for b in range(len(array[a])):
            if b != len(array[a]) - 1:
                print(array[a][b], end=" ")
            else:
                print(array[a][b])
    print()

def redefine_matrice(key:list, message:list, total:int):
    size = len(key)
    cols = total / size
    if cols != int(cols):
        cols+=1
    cols= int(cols)
    matrice = [[0 for _ in range(size)] for _ in range(cols)]
    i = 0
    j = 0
    for y in range(cols):
        for x in range(size):
            matrice[y][x] = message[j][i]
            i+=1
            if i == len(message):
                i = 0
                j+=1
    return matrice

def crypt_matrice(key:list, message:list):
    res = 0
    for cols in range(len(message)):
        for rows in range(len(key)):
            for pos in range(len(key)):
                res += (message[cols][pos] * key[pos][rows])
            rows+=1
            if cols != len(message)-1:
                print(res, end = " ")
            elif rows != len(key):
                print(res, end=" ")
            else:
                print(res)
            res = 0
        rows = 0
        cols+=1

def transpose_matrice(message):
    matrice = [[0 for _ in range(len(message))] for _ in range(len(message[0]))]
    for x in range(len(message)):
        for y in range(len(message[0])):
            matrice[y][x] = message[x][y]

def get_message_size(message:str):
    count = 1
    for i in range(len(message)):
        if message[i] == " ":
            count+=1
    return count

def get_crypted_message(message:str):
    count = get_message_size(message)
    cote = math.sqrt(count)
    if cote != int(cote):
        cote+=1
    cote = int(cote)
    array = [[0 for _ in range(cote)] for _ in range(cote)]

    res = 0
    x = 0
    y = 0
    for i in range(len(message)):
        if message[i] != " ":
            res = res * 10
            res = res + int(message[i])
        else:
            array[x][y] = res
            y += 1
            if y >= cote:
                x += 1
                y = 0
            res = 0
    array[x][y] = res
    return array

def mirror_matrice(matrix:list):
    matrice = [[0 for _ in range(len(matrix))] for _ in range(len(matrix[0]))]
    for x in range(len(matrix)):
        for y in range(len(matrix[0])):
            matrice[y][x] = matrix[x][y]
    return matrice

def cipher(tab:list):
    if len(tab) < 2:
        exit(84)
    if usage(sys.argv[1]) == 1:
        exit(0)
    if len(tab) != 4:
        exit(84)
    if len(sys.argv[1]) == 0 or len(sys.argv[2]) == 0:
        exit(84)
    key = get_key(sys.argv[2])
    print_matrice(key)
    if int(sys.argv[3]) == 0:
        message = get_message(sys.argv[1])
        matrice = redefine_matrice(key, message, len(sys.argv[1]))
        crypt_matrice(key, matrice)
        exit(0)
    if int(sys.argv[3]) == 1:
        matrice = get_crypted_message(sys.argv[1])
        print_matrice(matrice)
        matrix = mirror_matrice(matrice)
        print_matrice(matrix)
        mao = redefine_matrice(key, matrix, len(matrix)*len(matrix)-1)
        print_matrice(mao)
        print("Decrypted message:")
        exit(0)
    exit(84)

cipher(sys.argv)
