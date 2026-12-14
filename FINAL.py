# lcc final 1
import random
import brain

''' 
go home and write you code so you can get it in by testing aka the 11th aka today
mom can help you 
use the brain i have given you fool
don't die it is bad for your health 
make every room a function 
use the psudeocode to write you code
put every thing in a big loop 
use the asignment information
talk to ducks or stuffies 
testers evan addie dad
'''




while True:
    items=["meat","crowbar"]
    inventory = []
    rooms={"empty_exhibit":["water_bottle"],
           "monkey_house":[],
           "pengin_exhibit":[],
           "wolf_den":[],
           "restrooms":[],  
           "duck_pond":[],
           "panda_room":[],
           "reptile_house":[],
           "old_barn":[],
           "bear_den":["master_key"],
           "lion_den":[], }  
    
    visited=[]
    for item in items:
        while True:
                chosen_room=random.choice(list(rooms.keys()))
                if len(rooms[chosen_room]) == 0:
                    if chosen_room!="lion_den" and chosen_room!= "gates":
                        rooms[chosen_room].append(item)
                        break
    print(rooms)
  

    def game():
        '''put every other fuction in here'''
    
    
    def item_picked_up(items):
        print('jdjd')

       
    break
