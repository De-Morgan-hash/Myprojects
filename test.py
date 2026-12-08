
A = [[1, 2], [4], [3, 5]]

B = [[2, 5], [6, 10], [9, 11]]

def ismatrix(M):
    if not M:
        return False
        
    col = len(M[0])

    if col == 0:
        return False
        
    for row in M:
        if len(row) != col:
            return False
    return True

def issquare(M):
    row = len(M)
    col = len(M[0])

    return row == col

print(ismatrix(A), ismatrix(B))
print(issquare(A), issquare(B))

def matrix_add(M, N):
    result = []

    for i in range(len(M)):
        row = []
        for j in range(len(M[0])):
            row.append(M[i][j] + N[i][j])

        result.append(row)
    return result

C = [[1, 5], [4, 6], [3, 2]]
D = [[5, 7], [0, -5], [9, 12]]
print(matrix_add(C, D))

def matrix_add2(M, N):
    return [ 
    [M[i][j] + N[i][j] for j in range(len(M[0]))] for i in range(len(M))
    ]

print(matrix_add2(C, D))


def transpose(M):
    result = []

    for j in range(len(M[0])):
        row = []
        for i in range(len(M)):
            row.append(M[i][j])

        result.append(row)

    return result

print(transpose(C));

def transpose2(M):
    return [
        [M[i][j] for i in range(len(M))] for j in range(len(M[0]))
    ]

print(transpose2(C))
