from abc import ABC, abstractmethod

class Door_position(ABC):
    @abstractmethod
    def open(self):
        pass
    @abstractmethod
    def close(self):
        pass
    
class item():
    def __init__(self, name, mass):
        self.name = name
        self.mass = mass

    def __str__(self):
        return (f'{self.name} - масса {self.mass}кг')

class Put_take(ABC):
    @abstractmethod
    def put(self, name):
        pass
    @abstractmethod
    def take(self, name):
        pass
class Main(Door_position, Put_take, item):
    def __init__(self):
        self.mass = 0
        self.max_mass = 50
        self.position = False
        self.products: list[item] = []
    def open(self):
        self.position = True
        print('Холодильника открыт')
    def close(self):
        self.position = False
        print('Холодильник закрыт')
    def put(self, item: item):
        if self.position == True:
            if self.mass + item.mass <= self.max_mass:
                self.mass += item.mass
                self.products.append(item)
            else:
                print(f'Холодильник заполнен, невозможно положить в него {item.name}')
        else: 
            print("Дверь холодильника закрыта, невохможно положить продукт")
    def take(self, item: item):
        if self.position == True and item in self.products:
            for i in range(len(self.products)):
                if self.products[i] == item:
                    self.products.pop(i)
                    self.mass -= item.mass
                    break
        else:
            print("Этого продукта нет в холодильнике")
    def content(self):
        print("Содержимое холодильника: ")
        if len(self.products) == 0:
            print("Пусто")
        else:
            for item in self.products:
                print(item)
            print(f'Заполнено {item.mass} кг')

