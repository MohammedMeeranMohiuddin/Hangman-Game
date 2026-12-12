import json
import random


class HangmanGame:
    def __init__(self) -> None:
        self.data = self.get_data('data.json')
        self.hangman = self.get_data('hangman.json')

        self.words = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

        self.user_inputs = []
        self.running = True
        self.tries = 0

    def get_data(self,file_name):
        '''returns the data'''
        with open(file_name,'r') as data:
            return json.load(data)

    def get_word(self):
        '''returns and index for the word'''
        return random.choice(self.data)

    def manage_keys(self,input):
        '''Removes The Keys'''

        #TODO: Add THE Limit to keys and avoid repeated inputs / keys

        self.words = self.words.replace(input,'')

    def process_word(self,word,user_inputs):
        '''---'''

        out = ''

        for letter in word:
            if letter in user_inputs:
                out += letter
            else:
                out += '_'

        print(out)

               
    def run(self):
        word = self.get_word()
        
        while self.running:
            if self.tries < len(self.hangman) - 1:
                user_input = input('Enter The Guess : ')

                if len(user_input) > 1:
                    print('Enter Only One Word')
                else:
                        print(self.tries)
                        print(len(self.hangman))
                        self.tries += 1
                        print(self.hangman[self.tries])
                        self.user_inputs.append(user_input)
                        self.process_word(word,self.user_inputs)
            else:
                print('Game Over')
                print(f"The word Was {word}")
                self.running = False



HangmanGame().run()