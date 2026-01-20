import sys
import math

#  Get data :

def get_message(string:str):
    cote = math.sqrt(len(string))
    x = 0
    y = 0
    if cote != int(cote):
        cote+=1
    cote = int(cote)
    array = [[0 for _ in range(cote)] for _ in range(cote)]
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
    x = 0
    y = 0
    if cote != int(cote):
        cote+=1
    cote = int(cote)
    array = [[0 for _ in range(cote)] for _ in range(cote)]
    for i in range(len(string)):
        array[x][y] = ord(string[i])
        y += 1
        if y >= cote:
            x += 1
            y = 0
    print("Key matrix:")
    return array

# Usage :

def usage(flag:str):
    if flag == "-h":
        with open('usage.txt', 'r') as f:
            print(f.read())
        return 1
    return 0

# Print :

def print_matrice(array:list):
    cote = len(array)
    for a in range(cote):
        for b in range(len(array[a])):
            if b != len(array[a]) - 1:
                print(array[a][b], end=" ")
            else:
                print(array[a][b])
    print()

def print_message(decrypted_matrix:list):
    message = str()
    for row in range(len(decrypted_matrix)):
        for col in range(len(decrypted_matrix[0])):
            val = round(decrypted_matrix[row][col])
            if val > 0:
                message += chr(val)
    print("Decrypted message:")
    print(message)

# Crypt:

def redefine_matrice(key:list, message:list, total:int):
    size = len(key)
    cols = total / size
    idx = 0
    flat = list()
    if cols != int(cols):
        cols+=1
    cols= int(cols)
    for r in range(len(message)):
        for c in range(len(message[0])):
            flat.append(message[r][c])
    flat = flat[:total]
    while len(flat) < cols * size:
        flat.append(0)
    matrice = [[0 for _ in range(size)] for _ in range(cols)]
    for y in range(cols):
        for x in range(size):
            matrice[y][x] = flat[idx]
            idx += 1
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

# Decrypt : 

def multiply_matrices(mat1:list, mat2:list):
    if len(mat1[0]) != len(mat2):
        exit(84)
    result = [[0 for _ in range(len(mat2[0]))] for _ in range(len(mat1))]
    for i in range(len(mat1)):
        for j in range(len(mat2[0])):
            for k in range(len(mat2)):
                result[i][j] += mat1[i][k] * mat2[k][j]
    return result

def transpose_matrice(message:str):
    matrice = [[0 for _ in range(len(message))] for _ in range(len(message[0]))]
    for x in range(len(message)):
        for y in range(len(message[0])):
            matrice[y][x] = message[x][y]
    return matrice

def get_cofactor_matrix(matrix:list):
    cofactors = [[0 for _ in range(len(matrix))] for _ in range(len(matrix))]
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            minor = get_submatrix(matrix, i, j)
            minor_det = calculate_determinant(minor)
            cofactors[i][j] = ((-1) ** (i + j)) * minor_det
    return cofactors

def get_submatrix(matrix:list, exclude_row:int, exclude_col:int):
    submatrix = list()
    for i in range(len(matrix)):
        if i == exclude_row:
            continue
        row = list()
        for j in range(len(matrix)):
            if j == exclude_col:
                continue
            row.append(matrix[i][j])
        submatrix.append(row)
    return submatrix

def calculate_determinant(matrix:list):
    det = 0
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    for j in range(len(matrix)):
        minor = get_submatrix(matrix, 0, j)
        cofactor = ((-1) ** j) * matrix[0][j] * calculate_determinant(minor)
        det += cofactor
    return det

def inverse_matrix(matrix:list):
    det = calculate_determinant(matrix)
    if abs(det) < 1e-10:
        exit(84)
    cofactors = get_cofactor_matrix(matrix)
    comatrix = transpose_matrice(cofactors)
    inverse = [[comatrix[i][j] / det for j in range(len(matrix))] for i in range(len(matrix))]
    return inverse

def get_encrypted_matrix_from_string(message_str:str, key_size:int):
    numbers = list()
    temp = str()
    idx = 0
    for char in message_str:
        if char == " ":
            if temp:
                numbers.append(int(temp))
                temp = ""
        else:
            temp += char
    if temp:
        numbers.append(int(temp))
    total_numbers = len(numbers)
    num_rows = total_numbers // key_size
    if total_numbers % key_size != 0:
        num_rows += 1
        while len(numbers) < num_rows * key_size:
            numbers.append(0)
    matrix = [[0 for _ in range(key_size)] for _ in range(num_rows)]
    for row in range(num_rows):
        for col in range(key_size):
            matrix[row][col] = numbers[idx]
            idx += 1
    return matrix

# Filepath :

def filepath(filepath:str):
    with open(filepath, 'r') as f:
        # print(f.read())
        string = (f.read())
    tab = list()
    tab = string.split("\n")
    i = 0
    print(tab)
    tab2 = list()
    while (i != len(tab)):
        tab2.append(tab[i].split("/p"))
        i += 1
    # print(tab2[1][1])
    i = 0
    print(len(tab2))
    while (i != len(tab2)):
        print("\n",i, "\n")
        key = get_key(tab2[i][1])
        if int(tab2[i][2]) == 0:
            print_matrice(key)
            message = get_message(tab2[i][0])
            matrice = redefine_matrice(key, message, len(tab2[i][0]))
            crypt_matrice(key, matrice)
        if int(tab2[i][2]) == 1:
            key = inverse_matrix(key)
            print_matrice(key)
            encrypted_matrix = get_encrypted_matrix_from_string(tab2[i][0], len(key))
            decrypted_matrix = multiply_matrices(encrypted_matrix, key)
            print_message(decrypted_matrix)
        i += 1
    return 0

#  Main :

def cipher(tab:list):
    if len(tab) < 2:
        exit(84)
    if usage(sys.argv[1]) == 1:
        exit(0)
    if filepath(sys.argv[1]) == 1:
        exit(0)
    if len(tab) != 4:
        exit(84)
    if len(sys.argv[1]) == 0 or len(sys.argv[2]) == 0:
        exit(84)
    key = get_key(sys.argv[2])
    if key is None:
        exit(84)
    if int(sys.argv[3]) == 0:
        print_matrice(key)
        message = get_message(sys.argv[1])
        matrice = redefine_matrice(key, message, len(sys.argv[1]))
        crypt_matrice(key, matrice)
        exit(0)
    if int(sys.argv[3]) == 1:
        key = inverse_matrix(key)
        print_matrice(key)
        encrypted_matrix = get_encrypted_matrix_from_string(sys.argv[1], len(key))
        decrypted_matrix = multiply_matrices(encrypted_matrix, key)
        print_message(decrypted_matrix)
        exit(0)
    exit(84)

cipher(sys.argv)
