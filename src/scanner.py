from .token import Token
from .token_type import TokenType 
from .error import ErrorReporter

class Scanner:
    def __init__(self, source : str):
        self.source = source
        self.tokens : list[Token] = list()
        self.start = 0
        self.current = 0
        self.line = 1
        self.keywords = {
            "and": TokenType.AND,
            "class": TokenType.CLASS,
            "else": TokenType.ELSE,
            "false": TokenType.FALSE,
            "fun": TokenType.FUN,
            "for": TokenType.FOR,
            "if": TokenType.IF,
            "nil": TokenType.NIL,
            "or": TokenType.OR,
            "print": TokenType.PRINT,
            "return": TokenType.RETURN,
            "super": TokenType.SUPER,
            "this": TokenType.THIS,
            "true": TokenType.TRUE,
            "var": TokenType.VAR,
            "while": TokenType.WHILE,
        }
        
    
    def is_at_end(self) -> bool:
        """Return true if the pointer has reached the end of the file"""
        return self.current >= len(self.source)


    def advance(self) -> str:
        """Retrieve the current character and increment the pointer"""
        c : str = self.source[self.current]
        self.current += 1
        return c

    
    def peek(self) -> str:
        """Return the next character without moving the pointer"""
        if self.is_at_end():
            return "\0"

        return self.source[self.current]


    def addToken(self, ttype : TokenType, literal = None):
        """Adds the current token"""
        text : str = self.source[self.start:self.current]
        self.tokens.append(Token(ttype, text, literal, self.line))
        pass


    def isNext(self, expected : str) -> bool:
        """Return true and increment pointer if the expected character matches the next character"""
        if self.is_at_end():
            return False

        if self.source[self.current] != expected:
            return False

        self.current += 1
        return True


    def string(self):
        """Handle the string lexeme"""
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.line += 1

            self.advance()

        if(self.is_at_end()):
            ErrorReporter.error(self.line, "Unterminated string")
            
        # The closing "
        self.advance()

        value : str = self.source[self.start+1:self.current-1]
        self.addToken(TokenType.STRING, value)
        
    
    def is_digit(self, c : str) -> bool:
        return c in "0123456789"


    def number(self):
        while self.is_digit(self.peek()):
            self.advance()

        if self.peek() == '.' and self.is_digit(self.peekNext()):
            self.advance()

            while self.is_digit(self.peek()):
                self.advance()

        self.addToken(TokenType.NUMBER, float(self.source[self.start:self.current]))


    def peekNext(self) -> str:
        if(self.current + 1 >= len(self.source)):
            return "\0"

        return self.source[self.current+1]


    def is_alpha(self, c : str) -> bool:
        return (c >= "a" and c <= "z") or (c >= "A" and c <= "Z") or c == "_"

    
    def is_alpha_numeric(self, c : str) -> bool:
        return self.is_digit(c) or self.is_alpha(c)


    def identifier(self):
        while self.is_alpha_numeric(self.peek()):
            self.advance()

        text : str = self.source[self.start:self.current]
        ttype : TokenType = self.keywords.get(text)
        if ttype == None:
            ttype = TokenType.IDENTIFIER

        self.addToken(ttype, text)


    def scanToken(self):
        c : str = self.advance() # The next character

        match c:
            # Single character tokens
            case '(': self.addToken(TokenType.LEFT_PAREN)
            case ')': self.addToken(TokenType.RIGHT_PAREN)
            case '{': self.addToken(TokenType.LEFT_BRACE)
            case '}': self.addToken(TokenType.RIGHT_BRACE)
            case '+': self.addToken(TokenType.PLUS)
            case '-': self.addToken(TokenType.MINUS)
            case '*': self.addToken(TokenType.STAR)
            case '.': self.addToken(TokenType.DOT)
            case ',': self.addToken(TokenType.COMMA)
            case ';': self.addToken(TokenType.SEMICOLON)
            case '/':
                if self.isNext() == '/':
                    while self.peek() != '\n' and not self.is_at_end():
                        self.advance()
                else:
                    self.addToken(TokenType.SLASH)



            # Single or Double character tokens
            case '!': self.addToken(TokenType.BANG_EQUAL if self.isNext('=') else TokenType.BANG)
            case '=': self.addToken(TokenType.BANG_EQUAL if self.isNext('=') else TokenType.BANG)
            case '>': self.addToken(TokenType.BANG_EQUAL if self.isNext('=') else TokenType.BANG)
            case '<': self.addToken(TokenType.BANG_EQUAL if self.isNext('=') else TokenType.BANG)

            # Identifiers or Literals
            # String
            case '"': self.string()

            case ' ' | '\t' | '\r': pass

            case '\n': self.line += 1

            case _:
                if self.is_digit(c):
                    self.number()
                elif self.is_alpha(c):
                    self.identifier()
                else:
                    ErrorReporter.error(self.line, "Unidentified character")


    def scanTokens(self) -> list[Token]:
        """Returns the list of tokens"""
        # Add tokens to self.tokens
        while not self.is_at_end():
            self.start = self.current
            self.scanToken()


        self.tokens.append(Token(TokenType.EOF, "", None, self.line))
        return self.tokens