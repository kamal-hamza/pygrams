from kiwisolver import Solver
from kiwisolver import Constraint
from kiwisolver import Variable

def twoBoxProblem() -> None:
    solver = Solver()
    x_a = Variable("x_a")
    w_a = Variable("w_a")
    x_b = Variable("x_b")
    w_b = Variable("w_b")
    
    constraints: list[Constraint] = [x_a == 0, w_a == 100, x_b == x_a + w_a + 20]
    
    for constraint in constraints:
        solver.addConstraint(constraint)
        
    solver.updateVariables()
    
    print(f"x_a: {x_a.value()}")
    print(f"x_b: {x_b.value()}")
    

def main() -> None:
    twoBoxProblem()
    return None
    
    
if __name__ == "__main__":
    main()