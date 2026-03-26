import argparse
from .scanner import Scanner
from .token import Token
from .error import ErrorReporter

class Lox:
    """Main class for the Lox Interpreter"""
    # hadError : bool = False  # remove this, use ErrorReporter.hadError

    @classmethod
    def parse_args(cls):
        parser = argparse.ArgumentParser()
        parser.add_argument("filepath", nargs="?", type=str, default="")
        return parser.parse_args()


    @classmethod
    def run(cls, source : str):
        """Takes source code as string and returns a list of tokens"""
        scanner = Scanner(source)
        tokens : list[Token] = scanner.scanTokens()

        for token in tokens:
            print(token)
       


    @classmethod
    def run_prompt(cls):
        """REPL like prompt"""

        while True:
            try:
                line = input("> ")
            except EOFError: # Ctrl+D
                print("\nTerminating!")
                break
            except KeyboardInterrupt: # Ctrl+C
                print("\nKeyboardInterrupt")
            else:
                cls.run(line)
                ErrorReporter.hadError = False # Reset after every run to prevent exit


    @classmethod
    def run_file(cls, filepath : str):
        """When the filepath argument is provided"""
        source = ""
        with open(filepath, "r") as file:
            source = file.read()

        cls.run(source)
        if ErrorReporter.hadError:
            exit(65)


    @classmethod
    def entry(cls):
        # if file arg given -> read file as a string
        # otherwise run repl
        args = cls.parse_args()

        if args.filepath == "":
            # run REPL
            cls.run_prompt()
        else:
            cls.run_file(args.filepath)
    

    @classmethod
    def error(cls, line : int, message : str):
        ErrorReporter.error(line, message)

    
    @classmethod
    def report(line : int, where : str, message : str):
        ErrorReporter.report(line, where, message)


def main():
    Lox.entry()

if __name__ == "__main__":
    main()