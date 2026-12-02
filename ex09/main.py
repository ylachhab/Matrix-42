from matrix_lib.matrix import Matrix

def main():
    a = Matrix([
        [1., 2.],
        [3., 4.]
    ])

    print(a.transpose().data, a.transpose().data == [
        [1., 3.],
        [2., 4.]
    ])

    a = Matrix([
        [1., 2., 3.],
        [4., 5., 6.]
    ])

    print(a.transpose().data, a.transpose().data == [
        [1., 4.],
        [2., 5.],
        [3., 6.]
    ])

    a = Matrix([[1., 2., 3.]])

    print(a.transpose().data, a.transpose().data == [
        [1.],
        [2.],
        [3.]
    ]
    )

    a = Matrix([
        [1., 2.], 
        [3., 4.]
    ])
    print(a.transpose().data, a.transpose().data == [[1., 3.], [2., 4.]])

    a = Matrix([[1., 2.], [3., 4.], [5., 6.]])
    print(a.transpose().data, a.transpose().data == [[1., 3., 5.], [2., 4., 6.]])

if __name__ == "__main__":
    main()