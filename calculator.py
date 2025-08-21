HISTORY_FILE = "python-calculetor-app\history.txt" # Your txt file path

def save_to_history(expretions, result):
# Load file
    with open(HISTORY_FILE, 'r') as file:
        f = file.readlines()
        idx = len(f) + 1
    with open(HISTORY_FILE, 'a') as file:
        file.write(f"[{idx}] {expretions} = {result}\n")

def calculate():
    get_input = input("\nEnter your calculetions (+ - * / ^): ").split()

    if len(get_input) != 3:
        print("Invalid formate")
    else:
        num1 = float(get_input[0])
        oparetor = get_input[1]
        num2 = float(get_input[2])

        match oparetor:
            case '+': result = num1 + num2
            case '-': result = num1 - num2
            case '*': result = num1 * num2
            case '/':
                if num2 == 0: print("Error: can't divide by 0"); return
                else: result = num1 / num2
            case '^': result = num1 ** num2
            case _: print("Invalid command!")
        print(f"Result: {result}")
        expretion = f"{get_input[0]} {oparetor} {get_input[2]}"
        save_to_history(expretion, result)

def show_history():
    with open(HISTORY_FILE, 'r') as file:
        f = file.read()
        if len(f) == 0: 
            print("History are Empty!")
        else:
            print("\n------------------------")
            print("Your all history:")
            print(f"{f}\n")

def clear_history():
    with open(HISTORY_FILE, 'w') as file:
        file.close
        print("\nYour History Deleted!")

while True:
    print("\n--------- Python calculetor ----------")
    print("1. Calculate")
    print("2. Show History")
    print("3. Clear History")
    print("0. Exit")
    get_user_choice = input("Enter your choice: ")

    match get_user_choice:
        case '1' : calculate() 
        case '2' : show_history() 
        case '3' : clear_history() 
        case '0' : print("Calculator closed!"); exit() 
        case _ : print(f"'{get_user_choice}' Not Found!")