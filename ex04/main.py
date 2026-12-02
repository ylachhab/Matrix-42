from matrix_lib.vector import Vector

def main():
    u = Vector([0., 0., 0.])
    print(u.norm_1(), u.norm_1() == 0.)
    print(u.norm(), u.norm() == 0.)
    print(u.norm_inf(), u.norm_inf() == 0.)

    u = Vector([1., 2., 3.])
    print(u.norm_1(), u.norm_1() == 6.)
    print(u.norm(), u.norm() == 3.74165738)
    print(u.norm_inf(), u.norm_inf() == 3.)

    u = Vector([-1., -2.])
    print(u.norm_1(), u.norm_1() == 3.)
    print(u.norm(), u.norm() == 2.236067977)
    print(u.norm_inf(), u.norm_inf() == 2.)

    u = Vector([-3., 4.])
    print(u.norm_1(), u.norm_1() == 7.)
    print(u.norm(), u.norm() == 5.)
    print(u.norm_inf(), u.norm_inf() == 4.)

    u = Vector([1.])
    print(u.norm_1(), u.norm_1() == 1.)
    print(u.norm(), u.norm() == 1.)
    print(u.norm_inf(), u.norm_inf() == 1.)


if __name__ == "__main__":
    main()