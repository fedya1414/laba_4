#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 10:21:45 2026

@author: ruban
"""

class Animal:
    def __init__(self, name):
        self.name = name
        
    def speak(self):
        print (f"{self.name} makes a sound!")
        
class Cat(Animal):
    def speak(self):
        return f"{self.name} makes a Meows!"
    
class Dog(Animal):
    def speak(self):
        return f"{self.name} makes a Bark!"
    
dog = Dog("Boss")
cat = Cat("Murzik")

#print(dog.speak())
#print(cat.speak())

def animal_sound(animal):
    print(animal.speak())
    
    
animal_sound(cat)
animal_sound(dog)