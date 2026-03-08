import re

lines = ['used a powerful Gigaimpact and did defeat Mewtwo, which lost',
         'It used Gigaimpact',
         'Gigaimpact was used.',
         'I lost my phone',
         'It used Hyperbeam against Groink']

def handle_used(line):
    print('used')
def handle_lost(line):
    print('lost')
def handle_special(line):
    print('special')
def handle_unordered(line):
    print('unordered')

rules = [
    (lambda l: re.search("^used.*Gigaimpact.*", l) is not None, handle_special),
    (lambda l: re.search('used.*Gigaimpact.*', l) is not None, handle_unordered),
    (lambda l: "used" in l, handle_used),
    (lambda l: "lost" in l, handle_lost),
]

for line in lines:
    print(line)
    for condition, func in rules:
        print(condition(line))
        if condition(line):
            func(line)
            break