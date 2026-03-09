"""
    Factory Pattern
    1. Multiple sub classes that has slughtly different implementations of the same interface
    2. Each sub class implements inherits a common parent
    3. The object is instantiated by a common interface class that determines which sub class to instantiate based on the input parameters
"""

from abc import ABC, abstractmethod

class Pizza(ABC):
    '''
        Pizza base class 
        1. Defines an abstract method prepare which defines how the pizza is prepared
    '''

    @abstractmethod
    def prepare(self):
        '''
            Defines the way pizza is made
        '''
        pass


class CheesePizza(Pizza):
    '''
     
    '''
    def prepare(self):
        print(
            """
                How to make a cheese pizza:-
                1. Kneed the dough 
                2. Make the base 
                3. Add veggies 
                4. Add cheese as per your liking 
            """
            )

class PeperoniPizza(Pizza):
    def prepare(self):
        print(
              """
                How to make a Peporoni Pizza:-
                1. Kneed dough
                2. Make the base
                3. Add veggies
                4. Add Peporoni
                4. Add 50 gms of cheese
              """
             )
    

class PizzaFactory():
    '''
     1. Works as the interface for creating objects of the Pizza Super class 
     2. Takes the type of pizza as input and returns the object of the respective class
     3. The upstream code doesnt worry about the nitigrity of the required class and object

     pizzaTypeMap:dict -> acts as a registry for all the different types of pizzas
     makePizza() -> takes the type of pizza as input and returns the pizza object
    '''

    @staticmethod
    def makePizza(pizzaType:str) -> Pizza:
            '''
             Takes the input of pizza type and returns the pizza prepare output
            '''
            pizzaTypeMap = {"Cheese Pizza":CheesePizza(), "Peperoni Piza":PeperoniPizza()}     
            return pizzaTypeMap.get(pizzaType, f"Incorrect pizza type the. following pizza are available - {', '.join(pizzaTypeMap.keys())}")

if(__name__ == '__main__'):
    pizza = PizzaFactory.makePizza('Peperon Piza')
    if(isinstance(pizza, Pizza)):
        pizza.prepare()
    else:
        print(pizza)