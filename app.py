# helpers is a package
# inputs is a module or a file

from helpers import inputs
from labs import Lab1, Lab2, Lab3, Lab4, Assignment


# this is the driver of the application
def main():
    while True:
        inputs.clear_console()
        print("----===== mod 7 menu ====----")
        print("\tLab 1")
        print("\tLab 2")
        print("\tLab 3")
        print("\tLab 4")
        print("\tAssignment")
        


        choice = inputs.get_int_in_range("\nSelect a lab: ", 1, 5)

        inputs.clear_console()
        if choice == 1:
            print("-- mod 7 lab 1 --\n\n")
            Lab1.run()
        elif choice == 2:
            print("-- mod 7 lab 2 --\n\n")
            Lab2.run()
        elif choice == 3:
            print("-- mod 7 lab 3 --\n\n")
            Lab3.run()
        elif choice == 4:
            print("-- mod 7 lab 4 --\n\n")
            Lab4.run()
        elif choice == 5:
            print("-- mod 7 Assignment --\n\n")
            Assignment.run() 
        input("\n\nPress enter to continue")


if __name__ == "__main__":
    main()

