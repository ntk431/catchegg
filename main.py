from tkinter import *
from basket import Basket
from egg import Egg
from random import randint
import textures
import world

KEYS = {'a': 65, 'd': 68}
FPS = 75
score = 0
game_over = False

AMOUNT_OF_EGGS = 10

root = Tk()
canvas = Canvas(root, width=world.WIDTH, height=world.HEIGHT, bg='#7FC7FF')
canvas.pack()


def update():
    root.after(1000 // FPS, update)

    if game_over:
        return

    basket.update()
    for egg in Egg.get_eggs_list():
        egg.update()

    check_collisions()


def spawn_eggs(amount):
    for i in range(amount):
        x = randint(0, world.WIDTH - textures.get_image_width('egg1'))
        egg = Egg(canvas, x)


def update_game():
    global game_over, score
    root.after(1, update_game)

    score = Egg.counting_eggs().get('caught')
    canvas.itemconfig(score_id, text=f'SCORE:{score}')

    if score == AMOUNT_OF_EGGS:
        canvas.itemconfig(game_status_text, text='Game over. You win')
        game_over = True

    if Egg.counting_eggs().get('not caught') > 0:
        canvas.itemconfig(game_status_text, text='Game over. You lose')
        game_over = True


def check_collisions():
    for egg in Egg.get_eggs_list():
        basket.intersects(egg)


def key_press(event):
    if event.keycode == KEYS.get('a'):
        basket.left()
    elif event.keycode == KEYS.get('d'):
        basket.right()


root.geometry(f'{world.WIDTH}x{world.HEIGHT}')
root.title('Catch the Falling egg!')
root.resizable(False, False)
root.attributes('-topmost', True)

textures.load()

floor_id = canvas.create_rectangle(0, world.HEIGHT / 1.25, world.WIDTH, world.HEIGHT, fill='#5DA130')

spawn_eggs(AMOUNT_OF_EGGS)
Egg.throw()

basket = Basket(canvas)

game_status_text = canvas.create_text(world.WIDTH / 2, world.HEIGHT / 2, text='', font=('Fixedsys', 36))
score_id = canvas.create_text(world.WIDTH - 65, 20, text=f'SCORE:{score}', font=('Fixedsys', 18))

update()
update_game()

root.bind('<KeyPress>', key_press)
root.mainloop()