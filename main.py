from greetings.messages import farewell, greet, introduce


def main():
    message = greet("Bruuy")
    goodbye = farewell("Bruuy")
    introduction = introduce("Bruuy", "Python Backend Development")
    print(message)
    print(goodbye)
    print(introduction)

if __name__ == "__main__":
    main()