from tkinter import PhotoImage

_images = {}


def load():
    _images['basket'] = PhotoImage(file='basket.png')
    _images['break_egg'] = PhotoImage(file='break_egg.png')
    for i in range(1, 5):
        _images[f'egg{i}'] = PhotoImage(file=f'egg{i}.png')


def get_image_width(name):
    return _images.get(name).width()


def get_image_height(name):
    return _images.get(name).height()


def get_image(name):
    return _images.get(name)
