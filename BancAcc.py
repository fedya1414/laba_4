#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 09:15:42 2026

@author: ruban
"""

class BankAccaunt:
    def __init__(self, accaunt_number, balance):
        self.accaunt_number = accaunt_number
        self.__balance = balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposite {amount}. New balance is {self.__balance}.")
    
first_acc_namber = "26425512"
first_acc_balance = 500
first_acc = BankAccaunt(first_acc_namber, first_acc_balance)

print(first_acc.accaunt_number)
print(first_acc.get_balance())
first_acc.deposit(150)