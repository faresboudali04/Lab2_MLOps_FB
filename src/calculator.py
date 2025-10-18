from src import utils


MENU = (
    "1) Add\n"
    "2) Subtract\n"
    "3) Multiply\n"
    "4) Divide\n"
    "q) Quit\n"
)


def get_choice(inp=input, out=print):
    out(MENU)
    return inp("Choose operation: ").strip().lower()


def get_two_numbers(inp=input):
    a = float(inp("Enter first number: ").strip())
    b = float(inp("Enter second number: ").strip())
    return a, b


def run(inp=input, out=print):
    while True:
        choice = get_choice(inp, out)
        if choice in {"q", "quit"}:
            out("Bye!")
            break
        try:
            a, b = get_two_numbers(inp)
            if choice == "1":
                out(f"Result: {utils.add(a, b)}")
            elif choice == "2":
                out(f"Result: {utils.subtract(a, b)}")
            elif choice == "3":
                out(f"Result: {utils.multiply(a, b)}")
            elif choice == "4":
                out(f"Result: {utils.divide(a, b)}")
            else:
                out("Invalid choice.")
        except ValueError:
            out("Invalid number. Please enter numeric values.")
        except ZeroDivisionError:
            out("Error: division by zero.")
