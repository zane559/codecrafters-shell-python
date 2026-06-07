import sys


def main():
    while True:

        sys.stdout.write("$ ")
        pass

    #users enter commnad if the command is not found it prints the error message
        command = input()
        print(f"{command}: command not found")

if __name__ == "__main__":
    main()
