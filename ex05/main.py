from matrix_lib.cosine import angle_cos
from matrix_lib.vector import Vector

def main():

    print(angle_cos(Vector([1., 0.]), Vector([1., 0.]))) # 1
    print(angle_cos(Vector([1., 0.]), Vector([0., 1.]))) # 0
    print(angle_cos(Vector([-1., 1.]), Vector([1., -1.]))) # -1
    print(angle_cos(Vector([2., 1.]), Vector([4., 2.]))) # 1
    print(angle_cos(Vector([1., 2., 3.]), Vector([4., 5., 6.]))) #  0.974631846
    print(angle_cos(Vector([8., 7.]), Vector([3., 2.]))) # 0.9914542955425437

if __name__ == "__main__":
    main()