class Box:
    def __init__(self, x1, x2, y1, y2, z1, z2):
        self.min_x = x1
        self.max_x = x2

        self.min_y = y1
        self.max_y = y2

        self.min_z = z1
        self.max_z = z2

    @property
    def width(self):
        return self.max_x - self.min_x

    @property
    def depth(self):
        return self.max_y - self.min_y

    @property
    def height(self):
        return self.max_z - self.min_z

    def is_valid(self):
        if self.min_x<0 or self.max_x<0 or self.min_y<0 or self.min_z<0 or self.max_y<0 or self.max_z<0:
            return False
        return True