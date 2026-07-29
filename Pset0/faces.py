def main():

    choice = input("please type something: ")
    
    convert(choice)


def convert(phrase):

    phrase = phrase.replace(":(", "🙁")

    phrase = phrase.replace(":)", "🙂")

    print(phrase)

while True:

   main()