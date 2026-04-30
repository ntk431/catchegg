class Hitbox:
    __STATE = 'hidden'
    __COLOR = '#00FF00'

    def __init__(self, canvas, pos_x, pos_y, width, height, padding=0):
        self.__canvas = canvas
        self.__x = pos_x
        self.__y = pos_y
        self.__width = width
        self.__height = height
        self.__pad = padding

        self.__id = None
        self.__create()

    def moveto(self, x, y):
        self.__x, self.__y = x, y
        self.__repaint()

    def intersects(self, other):
        if self.left > other.right:
            return False
        elif self.right < other.left:
            return False
        elif self.top > other.bottom:
            return False
        elif self.bottom < other.top:
            return False

        return True

    def __set_state(self, state):
        self.__canvas.itemconfig(self.__id, state=state)

    def __get_left(self):
        return self.__x - self.__pad

    def __get_right(self):
        return self.__x + self.__width + self.__pad

    def __get_top(self):
        return self.__y - self.__pad

    def __get_bottom(self):
        return self.__y + self.__height + self.__pad

    def __repaint(self):
        self.__canvas.moveto(self.__id, self.__x - self.__pad, self.__y - self.__pad)

    def __create(self):
        self.__id = self.__canvas.create_rectangle(self.__x - self.__pad, self.__y - self.__pad, self.__x + self.__width + self.__pad, self.__y + self.__height + self.__pad, outline=Hitbox.__COLOR, state=Hitbox.__STATE)

    left, right = property(__get_left), property(__get_right)
    top, bottom = property(__get_top), property(__get_bottom)
    state = property(None, __set_state)
