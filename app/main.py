import sys


def main():
    #this will make the program run indefinitely until the user exits it after the user inputs data and if the command is invalid and print the error prompt it will loop to the step 1 $
    while True:

        sys.stdout.write("$ ")
        pass

    #users enter commnad if the command is not found it prints the error message
        command = input()
        print(f"{command}: command not found")

if __name__ == "__main__":
    main()
