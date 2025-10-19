import json
import pygame as pg
import random

# Инициализация pg
pg.init()

# Размер окна
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 550

ICON_SIZE = 80

DOG_WIDTH = 310
DOG_HIGHT = 500

BUTTON_WIDTH = 200
BUTTON_HIEGHT = 60

FOOD_SIZE = 200
TOY_SIZE = 100

GRID = 10

FPS = 60

font = pg.font.Font(None, 40)
font_mini = pg.font.Font(None, 15)
font_maxi = pg.font.Font(None, 200)


def load_image(file, width, height):
    image = pg.image.load(file).convert_alpha()
    image = pg.transform.scale(image, (width, height))
    return image

def text_render(text):
    return font.render(str(text), True, 'black')


#Исходные данные 
new_game_data = {
    "happiness": 100,
    "satiety": 100,
    "health": 100,
    "money": 0,
    "coins_per_second": 1,
    "clothes": [
        {
            "name": "Синяя футболка",
            "price": 10,
            "image": "images/items/blue t-shirt.png",
            "is_using": False,
            "is_bought": False
        },
        {
            "name": "Ботинки",
            "price": 50,
            "image": "images/items/boots.png",
            "is_using": False,
            "is_bought": False
        },
        {
            "name": "Шляпа",
            "price": 50,
            "image": "images/items/hat.png",
            "is_using": False,
            "is_bought": False
        }
    ]
}

class Toy(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)

        file = random.choice(['images/toys/ball.png', 'images/toys/blue bone.png', 'images/toys/red bone.png'])

        self.image = load_image(file, TOY_SIZE, TOY_SIZE)
        self.rect = self.image.get_rect()

        self.rect.x = random.randint(GRID*9, SCREEN_WIDTH - GRID*23)
        self.rect.y = 30

    def update(self):
        self.rect.y += 2



class Dog(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)

        self.image = load_image('images/dog.png', DOG_WIDTH // 2, DOG_HIGHT // 2)
        self.rect = self.image.get_rect()

        self.rect.centerx = SCREEN_WIDTH // 2 
        self.rect.centery = SCREEN_HEIGHT - GRID * 14 

    def update(self):
        keys = pg.key.get_pressed()
        if keys[pg.K_a]:
            self.rect.x -= 2 
        if keys[pg.K_d]:
            self.rect.x += 2 








class MiniGame:
    def __init__(self,game):
        self.game = game 
        self.background = load_image('images/game_background.png', SCREEN_WIDTH, SCREEN_HEIGHT)

        #Начинаем игру
        self.new_game()

    def new_game(self):

        self.toys = pg.sprite.Group()

        self.dog = Dog()

        self.score = 0 

        self.start_time = pg.time.get_ticks()
        self.interval =  1000 * 15

    def update(self):

        self.toys.update()
        self.dog.update()

        if random.randint(0, 30) == 0:
            self.toys.add(Toy())

        hits = pg.sprite.spritecollide(self.dog, self.toys, True, pg.sprite.collide_rect_ratio(0.6))
        self.score += len(hits)

        if pg.time.get_ticks() - self.start_time > self.interval:
            self.game.happiness += int(self.score)
            self.game.mode = 'Main'

        self.dog.update()







    def draw(self,screen):
        screen.blit(self.background, (0, 0))

        screen.blit(self.dog.image, self.dog.rect)

        self.toys.draw(screen)

        score_text = text_render(self.score)
        screen.blit(score_text,(GRID * 12, GRID * 9))







class Item:
    def __init__(self, name, price, file, is_using, is_bought):
        self.name = name 
        self.price = price 
        self.file = file 
        self.image = load_image(file, DOG_WIDTH // 1.7, DOG_HIGHT // 1.7)
        self.is_using = is_using 
        self.is_bought = is_bought

        self.full_image = load_image(file, DOG_WIDTH, DOG_HIGHT)
        

class Food:
    def __init__(self,name, price, file, satiety, medicine_power=0):
        self.name = name
        self.price = price
        self.satiety = satiety
        self.medicine_power = medicine_power
        self.image = load_image(file, FOOD_SIZE, FOOD_SIZE)
        
class FoodMenu:
    def __init__(self,game):
        self.menu_page = load_image("images/menu/menu_page.png", SCREEN_WIDTH, SCREEN_HEIGHT)

        self.game = game 

        self.items = [Food('Мясо', 30, 'images/food/meat.png', 10),
                      Food('Корм', 40, 'images/food/dog food.png', 15),
                      Food('Элитный корм', 100, 'images/food/dog food elite.png', 25, medicine_power=2),
                      Food('Лекарство', 200, 'images/food/medicine.png', 0, medicine_power=10)]
        
        self.current_item = 0 
        
        self.render_item()

        self.next_button = Button('Вперед', SCREEN_WIDTH - BUTTON_WIDTH - GRID * 10, SCREEN_HEIGHT - GRID * 14,
                                 width=int(BUTTON_WIDTH // 1.2), height=int(BUTTON_HIEGHT // 1.2),func=self.to_next)
                                 
        self.previous_button = Button('Назад', GRID * 14, SCREEN_HEIGHT - GRID * 14,
                                      width=int(BUTTON_WIDTH // 1.2), height=int(BUTTON_HIEGHT // 1.2),
                                      func=self.to_previous)
        
        self.buy_button = Button('Cъесть', SCREEN_WIDTH // 2 - int(BUTTON_WIDTH // 1.5) // 2, SCREEN_HEIGHT // 2 + GRID * 10,
                                 width=int(BUTTON_WIDTH // 1.5), height=int(BUTTON_HIEGHT // 1.5),
                                 func=self.buy_and_eat) 
        
    def render_item(self):
        self.item_rect = self.items[0].image.get_rect()
        self.item_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.price_text = text = text_render(self.items[self.current_item].price)
        self.price_text_rect = self.price_text.get_rect()
        self.price_text_rect.center = (SCREEN_WIDTH // 2, GRID * 18)

        self.name_text = text_render(self.items[self.current_item].name)
        self.name_text_rect = self.name_text.get_rect()
        self.name_text_rect.center = (SCREEN_WIDTH // 2, GRID * 12)

    def update(self):
        ...

    def to_next(self):
        print('next')
        if self.current_item != len(self.items) - 1:
            self.current_item += 1
            self.render_item()

    def to_previous(self):
        if self.current_item != 0:
            self.current_item -= 1
            self.render_item()


    def buy_and_eat(self):
        food_item = self.items[self.current_item]

        if self.game.money >= food_item.price:
            self.game.money -= food_item.price

            self.game.satiety += food_item.satiety


            if self.game.satiety > 100:
                self.game.satiety = 100

            self.game.health += food_item.medicine_power
            if self.game.health > 100:
                self.game.health = 100 

          

        

    def draw(self,screen):
        screen.blit(self.menu_page, (0,0))

        screen.blit(self.items[self.current_item].image, self.item_rect)
        screen.blit(self.price_text, self.price_text_rect)
        screen.blit(self.name_text, self.name_text_rect)

        self.next_button.draw(screen)
        self.previous_button.draw(screen)
        self.buy_button.draw(screen)






class ClothesMenu:
    def __init__(self, game, data):
        self.game = game 
        
        self.menu_page = load_image('images/menu/menu_page.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.items = []
        for item in data:
            clothes_item = Item(item['name'], item['price'], item['image'], item['is_using'], item['is_bought'])
            self.items.append(clothes_item)
        self.current_item = 0

        self.render_item()


        self.next_button = Button('Вперед', SCREEN_WIDTH - BUTTON_WIDTH - GRID * 10, SCREEN_HEIGHT - GRID * 14,
                                  width=BUTTON_WIDTH // 1.2, height=BUTTON_HIEGHT // 1.2, func=self.to_next)
        self.previous_button = Button('Назад', GRID * 14, SCREEN_HEIGHT - GRID * 14,
                                      width=BUTTON_WIDTH // 1.2, height=BUTTON_HIEGHT // 1.2, func=self.to_previous)
    
        self.use_button = Button('Надеть', GRID * 14, SCREEN_HEIGHT - BUTTON_HIEGHT - GRID * 14,
                                width=BUTTON_WIDTH // 1.2, height=BUTTON_HIEGHT // 1.2,
                                func=self.use_item)
        
        self.buy_button = Button('Купить', SCREEN_WIDTH // 2 - int(BUTTON_WIDTH // 1.5) // 2, SCREEN_HEIGHT // 2 + GRID * 10,
                                width=int(BUTTON_WIDTH // 1.5), height=int(BUTTON_HIEGHT // 1.5),
                                func=self.buy)
    def use_item(self):
        if self.items[self.current_item].is_bought:
            self.items[self.current_item].is_using = not self.items[self.current_item].is_using

    def buy(self):
        clothes_item = self.items[self.current_item]
        if self.game.money >= clothes_item.price:
            self.game.money -= clothes_item.price
            clothes_item.is_bought = True

        
        
    
    
    def to_next(self):
        if self.current_item != len(self.items) - 1:
            self.current_item += 1
            self.render_item()



    def to_previous(self):
        # вычитаеи из current_item еденицу из индекса current_item не равно 0
        if self.current_item != 0:
            self.current_item -= 1
            self.render_item()
            
    

    def render_item(self):
        self.item_image = self.items[self.current_item].image
        self.item_rect = self.item_image.get_rect()
        self.item_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.price_text = text_render(self.items[self.current_item].price)
        self.price_text_rect = self.price_text.get_rect()
        self.price_text_rect.center = (SCREEN_WIDTH // 2, GRID * 18)

        self.name_text = text_render(self.items[self.current_item].name)
        self.name_text_rect = self.name_text.get_rect()
        self.name_text_rect.center = (SCREEN_WIDTH // 2, GRID * 12)





    def draw(self, screen):
        screen.blit(self.menu_page, (0,0))

        screen.blit(self.item_image, self.item_rect)
        screen.blit(self.price_text , self.price_text_rect)
        screen.blit(self.name_text, self.name_text_rect)

        self.next_button.draw(screen)
        self.previous_button.draw(screen)
        self.use_button.draw(screen)
        self.buy_button.draw(screen)






class Button:
    def __init__(self, text, x, y, width=BUTTON_WIDTH, height=BUTTON_HIEGHT, text_font=font, func=None):
        self.func = func

        self.image = load_image('images/button.png', width, height)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.text_font = text_font
        self.text = self.text_font.render(str(text), True, 'black')
        self.text_rect = self.text.get_rect()
        self.text_rect.center = self.rect.center

        self.is_pressed = False

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)

    def is_clicked(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                self.func()






class Game:
    def __init__(self):
    
        #Создание окна
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption('Виртуальеый питомец')

        with open('save.json',  encoding='utf-8') as f:
            data = json.load(f)

        self.happiness = data['happiness']
        self.satiety = data['satiety']
        self.health = data['health']
        self.money = data['money']
        self.coins_per_second = data['coins_per_second']

        self.mode = "Main" 

        # Загрузка фона
        self.background = load_image('images/background.png',SCREEN_WIDTH, SCREEN_HEIGHT )

        # Загрузка изображение для собаки
        self.body = load_image('images/dog.png', DOG_WIDTH, DOG_HIGHT)  



        #Загрузка иконок
        self.happiness_image = load_image('images/happiness.png', ICON_SIZE, ICON_SIZE)
        self.satiety_image = load_image('images/satiety.png', ICON_SIZE, ICON_SIZE)
        self.health_image = load_image('images/health.png', ICON_SIZE, ICON_SIZE)


        self.money_image = load_image('images/money.png', ICON_SIZE, ICON_SIZE)
        


        #Создание кнопок
        button_x = SCREEN_WIDTH - BUTTON_WIDTH - GRID

        self.eat_button = Button('Еда', button_x, GRID * 9, func=self.food_menu_on)
        self.clothes_button = Button('Одежда', button_x, GRID * 10 + BUTTON_HIEGHT, func=self.clothes_menu_on)
        self.play_button = Button('Игры', button_x, GRID * 11 + BUTTON_HIEGHT * 2, func=self.game_on)


        #Создание сообытия для автокликера 
        self.INCREASE_COINS  = pg.USEREVENT + 1 
        pg.time.set_timer(self.INCREASE_COINS, 1000)

        self.DECREASE = pg.USEREVENT + 2 
        pg.time.set_timer(self.DECREASE, 1000)

        #Создание события для автокликера
        self.INCREASE_COINS = pg.USEREVENT + 1
        pg.time.set_timer(self.INCREASE_COINS, 1000)

        #Объект меню
        self.clothes_menu = ClothesMenu(self, data['clothes'])
        self.food_menu = FoodMenu(self)
        self.mini_game = MiniGame(self)

        self.clock = pg.time.Clock()
        self.run()


        self.clothes_menu = ClothesMenu(self, data['clothes'])
        self.food_menu = FoodMenu(self)

        self.clock = pg.time.Clock()
        self.run()

    def clothes_menu_on(self):
        self.mode = 'Clothes menu'
        print(self.mode)

    def food_menu_on(self):
        self.mode = 'Food menu'
        print(self.mode)

    def game_on(self):
        self.mode = "Mini game"
        self.mini_game.new_game()
        print(self.mode)

    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                if self.mode == 'Game over':
                    data = new_game_data

                else:
                    data = {
                        "happiness": self.happiness,
                        "satiety": self.satiety,
                        'health': self.health,
                        'money': self.money, 
                        'coins_per_second': self.coins_per_second,
                        'clothes': []
                    }
                    for item in self.clothes_menu.items:
                        data['clothes'].append({'name': item.name,
                                                'price': item.price,
                                                'image': item.file,
                                                'is_using': item.is_using,
                                                'is_bought': item.is_bought})

                with open('save.json', 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=4)
                pg.quit()
                exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.mode = 'Main'

            if event.type == self.INCREASE_COINS:
                self.money += self.coins_per_second

            if event.type == self.DECREASE:
                chance = random.randint(1, 10)
                if chance <= 5:
                    self.satiety -= 1
                elif chance <= 9:
                    self.happiness -= 1
                else:
                    self.health -= 1

            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                self.money += self.coins_per_second
            
            if self.mode == 'Main':
                self.clothes_button.is_clicked(event)
                self.eat_button.is_clicked(event)
                self.play_button.is_clicked(event)

            elif self.mode == "Clothes menu":
                self.clothes_menu.next_button.is_clicked(event)
                self.clothes_menu.previous_button.is_clicked(event)
                self.clothes_menu.use_button.is_clicked(event)
                self.clothes_menu.buy_button.is_clicked(event)


            elif self.mode ==  'Food menu':
                self.food_menu.next_button.is_clicked(event)
                self.food_menu.previous_button.is_clicked(event)
                self.food_menu.buy_button.is_clicked(event)



    


       




    def update(self):
        #Условия проигрыша\

        if self.mode == 'Mini game':
            self.mini_game.update()


        if self.happiness <= 0 or self.satiety <= 0 or self.health <= 0:
            self.mode = 'Game over'


    def draw(self):
        #Отрисовка интерфейса
        self.screen.blit(self.background, (0, 0))

        self.screen.blit(self.happiness_image, (GRID, GRID))
        self.screen.blit(self.satiety_image, (GRID, GRID + ICON_SIZE))
        self.screen.blit(self.health_image, (GRID, GRID * 2 + ICON_SIZE * 2))
        self.screen.blit(self.money_image, (SCREEN_WIDTH - GRID - ICON_SIZE * 2, GRID))\
        


        self.screen.blit(text_render(self.happiness), (GRID + ICON_SIZE, GRID * 4))
        self.screen.blit(text_render(self.satiety), (GRID + ICON_SIZE, GRID * 4 + ICON_SIZE))
        self.screen.blit(text_render(self.health), (GRID + ICON_SIZE, GRID * 5 + ICON_SIZE * 2))
        self.screen.blit(text_render(self.money), (SCREEN_WIDTH - GRID - ICON_SIZE, GRID * 4))



        #Отрисовка кнопок
        self.clothes_button.draw(self.screen)
        self.eat_button.draw(self.screen)
        self.play_button.draw(self.screen)
        
        

        #Отрисовка собаки
        self.screen.blit(self.body, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, GRID * 10))
        # отрисовка одежды
        for item in self.clothes_menu.items:
            if item.is_using:
                self.screen.blit(item.full_image, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, GRID * 10 ))
          
        if self.mode == 'Clothes menu':
            self.clothes_menu.draw(self.screen)
        
        if self.mode == "Food menu":
            self.food_menu.draw(self.screen)


        if self.mode == 'Mini game':
            self.mini_game.draw(self.screen)

        if self.mode == 'Game over':
            text = font_maxi.render('ПРОИГРЫШ', True, 'red')
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(self.background, (0,0))
            self.screen.blit(text, text_rect)








    #Запуск игры 
    def run(self):
        while True:
            self.event()
            self.update()
            self.draw()
            pg.display.flip()
            self.clock.tick(FPS)


#Точка вхожа в игру
if __name__ == '__main__':
    Game()

         