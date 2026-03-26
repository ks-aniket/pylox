from .token_type import TokenType
class Token:
    """
    A token class consisting of the following info:
        ttoken: token type
        lexeme: The actual substring
        literal: value in case of identifier, string, or number
        line: lexeme's line number
    """
    def __init__(self, ttype : TokenType, lexeme : str, literal, line : int):
        self.ttype = ttype
        self.lexeme = lexeme
        self.literal = literal
        self.line = line


    def __repr__(self):
        return f"{self.ttype} {self.lexeme} {self.literal}"

