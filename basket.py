from tkinter import NW
from hitbox import Hitbox
import textures
import world


class Basket:
    __SPEED = 2.5
    LIFTING = 10

    def __init__(self, canvas):
        self.__canvas = canvas
        self.__x = world.WIDTH / 2 - textures.get_image_width('basket') / 2
        self.__Y = world.HEIGHT - textures.get_image_height('basket') - Basket.LIFTING

        self.__image = textures.get_image('basket')
        self.__vx, self.__dx = 0, 0

        self.__id = None
        self.__create()
        self.__hitbox = Hitbox(self.__canvas, self.__x, self.__Y, self.__image.width(), self.__image.height(), padding=3)

    def update(self):
        self.__dx = self.__vx * Basket.__SPEED

        self.__x += self.__dx
        self.__repaint()
        self.__update_hitbox()
        self.__check_out_of_world()

    def __update_hitbox(self):
        self.__hitbox.moveto(self.__x, self.__Y)

    def left(self):
        self.__vx = -1

    def right(self):
        self.__vx = 1

    def intersects(self, other):
        if self.__hitbox.intersects(other.hitbox):
            other.catch()

    def __undo_move(self):
        self.__x -= self.__dx

    def __check_out_of_world(self):
        if self.__hitbox.left <= 0 or self.__hitbox.right >= world.WIDTH:
            self.__undo_move()

    def __repaint(self):
        self.__canvas.moveto(self.__id, self.__x, self.__Y)

    def __create(self):
        self.__id = self.__canvas.create_image(self.__x, self.__Y, image=self.__image, anchor=NW)
