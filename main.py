def greet(name):
    return f"Hello, {name}!"

def farewell(name):
    return f"Goodbye, {name}!"

def introduce(name, role):
    return f"My name is {name}, and I am learning {role}."

def main():
    message = greet("Bruuy")
    goodbye = farewell("Bruuy")
    introduction = introduce("Bruuy", "Python Backend Development")
    print(message)
    print(goodbye)
    print(introduction)

if __name__ == "__main__":
    main()