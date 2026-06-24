#  first way to do it 

import random

def random_excuse ():

    excuse=""

    who = ['the dog','my granma','his turtle','my bird']
    what = ['eat','pissed','crushed','broked']
    when = ['before the class','right in time','when I finished','during my lunch','while I was praying']

    excuse= f' {who[random.randint(0, len(who)-1)]} {what[random.randint(0, len(what)-1)]} {when[random.randint(0, len(when)-1)]}'

    return excuse

print(random_excuse())


#  second way to do it
import random
 
def random_excuse():
    excuse = ""

    who = ['the dog', 'my grandma', 'his turtle', 'my bird']
    what = ['ate', 'peed', 'crushed', 'broke']
    when = ['before the class', 'right on time', 'when I finished', 'during my lunch', 'while I was praying']

    excuse= random.choice(who) + " " + random.choice(what) + " " + random.choice(when)
    return excuse

print(random_excuse())

