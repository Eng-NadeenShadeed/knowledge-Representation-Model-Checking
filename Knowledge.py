# Define symbols and logical operations

class Symbol(str):
    pass

def Not(p):
    return ('NOT', p)

def And(*args):
    return ('AND', args)

def Or(*args):
    return ('OR', args)

def Implication(p, q):
    return ('IMPLIES', p, q)

# Evaluate a formula in a given model
def evaluate(formula, model):
    if isinstance(formula, Symbol):
        return model[formula]
    op = formula[0]
    if op == 'NOT':
        return not evaluate(formula[1], model)
    elif op == 'AND':
        return all(evaluate(arg, model) for arg in formula[1])
    elif op == 'OR':
        return any(evaluate(arg, model) for arg in formula[1])
    elif op == 'IMPLIES':
        return (not evaluate(formula[1], model)) or evaluate(formula[2], model)
    else:
        raise ValueError(f"Unknown operator {op}")

# Generate all possible models
from itertools import product

def all_models(symbols):
    for values in product([True, False], repeat=len(symbols)):
        yield dict(zip(symbols, values))

# Model checking: does knowledge entail query?
def model_check(knowledge, query):
    symbols = list(get_symbols(knowledge) | get_symbols(query))
    for model in all_models(symbols):
        if evaluate(knowledge, model) and not evaluate(query, model):
            return False
    return True

# Extract all symbols from formula
def get_symbols(formula):
    if isinstance(formula, Symbol):
        return {formula}
    op = formula[0]
    if op in ('NOT',):
        return get_symbols(formula[1])
    elif op in ('AND', 'OR'):
        syms = set()
        for arg in formula[1]:
            syms |= get_symbols(arg)
        return syms
    elif op == 'IMPLIES':
        return get_symbols(formula[1]) | get_symbols(formula[2])
    else:
        return set()

# Define symbols
A = Symbol('Alarm')
E = Symbol('Empty')
S = Symbol('Armed')

# Knowledge base
knowledge = And(
    Implication(A, E),  # If Alarm then Empty
    Not(E),             # Building is not Empty
    Implication(E, S),  # If Empty then Armed
    Not(S)              # Security system is not Armed
)

# Queries
print("Does KB entail Alarm?", model_check(knowledge, A))
print("Does KB entail Empty?", model_check(knowledge, E))
print("Does KB entail Armed?", model_check(knowledge, S))
print("Does KB entail NOT Alarm?", model_check(knowledge, Not(A)))
