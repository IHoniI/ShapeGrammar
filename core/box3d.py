class Box3D:
    def __init__(self, x1, x2, y1, y2, z1, z2):
        self.min_x = x1
        self.max_x = x2

        self.min_y = y1
        self.max_y = y2

        self.min_z = z1
        self.max_z = z2

    def copy(self):
        return Box3D(
            self.min_x, self.max_x,
            self.min_y, self.max_y,
            self.min_z, self.max_z
        )

    @property
    def width(self):
        return self.max_x - self.min_x

    @property
    def depth(self):
        return self.max_y - self.min_y

    @property
    def height(self):
        return self.max_z - self.min_z

    @property
    def volume(self):
        return self.width * self.depth * self.height

    def is_valid(self):
        if self.min_x<self.max_x and self.min_y<self.max_y and self.min_z<self.max_z:
            return True
        return False