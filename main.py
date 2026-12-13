import json
import os
import platform
import random


class HangmanGame:
    def __init__(self) -> None:
        self.data = self.get_data('data.json')
        self.hangman = self.get_data('hangman.json')

        self.words = 'abcdefghijklmnopqrstuvwxyz'
        self.invalid_keys = '1234567890`~!@#$%^&*()_+{[}]|:;"<,>.?/}'

        self.user_inputs = []
        self.running = True
        self.wrong_tries = 0

        self.system = platform.system()

    def get_data(self,file_name):
        '''returns the data'''
        with open(file_name,'r') as data:
            return json.load(data)

    def get_word(self):
        '''word'''
        return random.choice(self.data)

    def manage_keys(self,letter):
        '''Removes The Keys'''

    
        if letter in self.words and letter not in self.invalid_keys:
            self.words = self.words.replace(letter,'')
            return False
        
        else:
            if not letter.isascii() or not letter.isalpha():
                print('Enter Only English Letters')
                return True
            else:
                print('Enter Only "Letters"')
            return True

    def process_word(self, word: str, user_inputs: list, current_input: str) -> str:
        '''Builds the partially revealed word'''

        out = ''

        if current_input not in word:
            self.wrong_tries += 1

        for letter in word:
            if letter in user_inputs:
                out += letter
            else:
                out += '_'

        return out

    def restore(self):
        self.choosen_word = self.get_word()
        self.wrong_tries = 0
        self.user_inputs = []
        self.words = 'abcdefghijklmnopqrstuvwxyz'
        self.word = '_' * len(self.choosen_word)

               
    def run(self):
        self.choosen_word = self.get_word()
        self.word = '_' * len(self.choosen_word)
        
        while self.running:
            print('\n----------------------------')
            print(self.hangman[self.wrong_tries])
            print('-----------------------------')
            print(f'Word:{self.word}')
            print('-----------------------------')
            print('Used Words:')
            for letter in self.user_inputs:
                print(    letter,end=',')
            print('\n-----------------------------')

            if self.wrong_tries < len(self.hangman) - 1 and '_' in self.word:
                user_input = input('Enter The Guess : ').strip().lower()

                if len(user_input) > 1:
                    print('Enter Only One letter')
                elif user_input == '':
                    print('Input Can\'t be Blank')
                else:
                    is_repeated = self.manage_keys(user_input)

                    if not is_repeated:
                        self.user_inputs.append(user_input)
                        self.word = self.process_word(self.choosen_word,self.user_inputs,user_input)

                    if self.system == 'Darwin':
                        os.system('clear')

                    else:
                        os.system('cls')

            elif '_' not in self.word:
                print('\n|-----------------------------|')
                print('|           Game Won          |')
                print('|-----------------------------|')
                loc_input = input('Will You Like To Play Again (y/n):').lower().strip()
                if loc_input == 'y':
                    self.restore()
                    
                elif loc_input == 'n':
                    self.running = False
                else:
                    print('Invalid Input')

            else:
                print('\n|-----------------------------|')
                print('|           Game Over         |')
                print('|-----------------------------|')
                print(f"The word Was {self.choosen_word}")
                loc_input = input('Will You Like To Play Again (y/n):').lower().strip()
                if loc_input == 'y':
                    self.restore()
                    
                elif loc_input == 'n':
                    self.running = False
                else:
                    print('Invalid Input')



HangmanGame().run()