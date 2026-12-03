from matrix_lib.matrix import Matrix

def main():
    u = Matrix([
    [ 1., -1.],
    [-1., 1.],
    ])
    print(u.determinant(), u.determinant() == 0.0)
    u = Matrix([
    [2., 0., 0.],
    [0., 2., 0.],
    [0., 0., 2.],
    ])
    print(u.determinant(), u.determinant() == 8.0)
    u = Matrix([
    [8., 5., -2.],
    [4., 7., 20.],
    [7., 6., 1.],
    ])
    print(u.determinant(), u.determinant() == -174.0)
    u = Matrix([
    [ 8., 5., -2., 4.],
    [ 4., 2.5, 20., 4.],
    [ 8., 5., 1., 4.],
    [28., -4., 17., 1.],
    ])
    print(u.determinant(), u.determinant() == 1032)
    u = Matrix([
    [1., 0., 0.],
    [0., 1., 0.],
    [0., 0., 1.],
    ])
    print(u.determinant(), u.determinant() == 1.0)


if __name__ == "__main__":
    main()