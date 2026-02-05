from __future__ import annotations
from lark import Lark, Transformer as t
import os, sys

__dir__ = os.path.dirname(__file__)

class Transformer(t):
    def __init__(self, visit_tokens = True):
        super().__init__(visit_tokens)
    
    class start:
        def __init__(self, children:list[Transformer.Expr]):
            self.children = children
        def __repr__(self):
            return " ".join([repr(child) for child in self.children])

    class Expr:
        def __init__(self,children:list[Transformer.Node|Transformer.NUMBER]):
            if 0 > len(children) > 2:
                Exception("the grammar is messed up")
            if len(children) == 2:
                self.lhs = children[0]
                self.rhs = children[1]
            else:
                self.rhs = children[0]
        def eval(self):return

    class add(Expr):
        def __repr__(self):
            return f"add({self.lhs},{self.rhs})"
        def eval(self):
            return self.lhs.eval() + self.rhs.eval()
    class sub(Expr):
        def __repr__(self):
            return f"sub({self.lhs},{self.rhs})"
        def eval(self):
            return self.lhs.eval() - self.rhs.eval()
    class mul(Expr):
        def __repr__(self):
            return f"mul({self.lhs},{self.rhs})"
        def eval(self):
            return self.lhs.eval() * self.rhs.eval()
    class div(Expr):
        def __repr__(self):
            return f"div({self.lhs},{self.rhs})"
        def eval(self):
            return self.lhs.eval() / self.rhs.eval()
    class pow(Expr):
        def __repr__(self):
            return f"pow({self.lhs},{self.rhs})"
        def eval(self):
            return self.lhs.eval() ** self.rhs.eval()
    
    class usub(Expr):
        def __repr__(self):
            return f"usub({self.rhs})"
        def eval(self):
            return -self.rhs.eval()
    
    class NUMBER:
        def __init__(self, value):
            self.value = float(value)
        def eval(self):
            return self.value
        def __repr__(self):
            return str(self.value)

class Parser:
      def __init__(self):
          self.grammar = open(os.path.join(__dir__,"grammar.lark")).read()
          self.parser = Lark(
              self.grammar,
          )
          self.transformer = Transformer()
      def parse(self, code:str, filename="<main>") -> list[Transformer.Expr]:
          transformer = self.transformer
          parser = self.parser

          try:
              parsedTree = parser.parse(code)
          except Exception as pe:
              print(pe)
              sys.exit(1)

          tree = transformer.transform(parsedTree)

          return tree.children

def main():
    parser = Parser()
    while True:
        user = input("> ")
        equations = parser.parse(user)

        for equation in equations:
            print(equation.eval())

main()