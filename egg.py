from tkinter import NW
from hitbox import Hitbox
from random import randint
import textures
import world


class Egg:
    __SPEED = 5
    __THROW_DELAY = 800

    __eggs = []
    __current_egg = 0

    @staticmethod
    def get_current_egg():
        if Egg.__current_egg >= len(Egg.__eggs):
            return

        return Egg.__eggs[Egg.__current_egg]

    @staticmethod
    def get_eggs_list():
        return [egg for egg in Egg.__eggs]

    @staticmethod
    def counting_eggs():
        caught_eggs, not_caught_eggs = 0, 0
        for egg in Egg.__eggs:
            if egg.caught is not None:
                if egg.caught:
                    caught_eggs += 1
                else:
                    not_caught_eggs += 1

        return {'caught': caught_eggs, 'not caught': not_caught_eggs}

    @staticmethod
    def throw():
        if Egg.__current_egg >= len(Egg.__eggs):
            return

        current_egg = Egg.__eggs[Egg.__current_egg]
        current_egg.__canvas.after(Egg.__THROW_DELAY, Egg.throw)
        current_egg.__throw()
        Egg.__current_egg += 1

    def __init__(self, canvas, pos_x):
        self.__canvas = canvas
        self.__x = pos_x
        self.__y = -textures.get_image_height(f'egg1')
        self.__state = 'normal'
        self.__is_caught = None

        self.__image = textures.get_image(f'egg{randint(1, 4)}')
        self.__dy = 0

        self.__id = None
        self.__create()
        self.__hitbox = Hitbox(self.__canvas, self.__x, self.__y, self.__image.width(), self.__image.height(), padding=3)
        Egg.__eggs.append(self)

    def update(self):
        self.__y += self.__dy
        self.__repaint()
        self.__update_hitbox()

        if self.__is_caught:
            return

        self.__check_not_caught()

    def __update_hitbox(self):
        self.__hitbox.moveto(self.__x, self.__y)

    def __throw(self):
        self.__dy = Egg.__SPEED

    def catch(self):
        self.__is_caught = True
        self.__state = 'hidden'
        self.__hitbox.state = 'hidden'
        self.__repaint()

    def __break(self):
        self.__is_caught = False
        self.__image = textures.get_image('break_egg')
        self.__hitbox.state = 'hidden'
        self.__repaint()

    def __check_not_caught(self):
        if self.__hitbox.bottom > world.HEIGHT:
            self.__break()

    def __get_hitbox(self):
        return self.__hitbox

    def __get_status(self):
        return self.__is_caught

    def __repaint(self):
        self.__canvas.moveto(self.__id, self.__x, self.__y)
        self.__canvas.itemconfig(self.__id, image=self.__image, state=self.__state)

    def __create(self):
        self.__id = self.__canvas.create_image(self.__x, self.__y, image=self.__image, anchor=NW, state=self.__state)

    caught = property(__get_status)
    hitbox = property(__get_hitbox)
