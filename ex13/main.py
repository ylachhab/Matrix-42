from matrix_lib.matrix import Matrix

def main():
    u = Matrix([
    [1., 0., 0.],
    [0., 1., 0.],
    [0., 0., 1.],
    ])
    print(u.rank(), u.rank() == 3)
    u = Matrix([
    [ 1., 2., 0., 0.],
    [ 2., 4., 0., 0.],
    [-1., 2., 1., 1.],
    ])
    print(u.rank(), u.rank() == 2)
    u = Matrix([
    [ 8., 5., -2.],
    [ 4., 7., 20.],
    [ 7., 6., 1.],
    [21., 18., 7.],
    ])
    print(u.rank(), u.rank() == 3)
    u = Matrix([
    [0., 0.],
    [0., 0.],
    ])
    print(u.rank(), u.rank() == 0)
    u = Matrix([
    [-7., 5.],
    [4., 6.],
    ])
    print(u.rank(), u.rank() == 2)

if __name__ == "__main__":
    main()