import ast
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def evaluate(node):

    if isinstance(node, ast.Expression):
        return evaluate(node.body)

    if isinstance(node, ast.Constant):

        if type(node.value) in (int, float):
            return node.value

        raise ValueError("Only numbers are allowed")

    if isinstance(node, ast.BinOp):

        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operator")

        return operation(
            evaluate(node.left),
            evaluate(node.right)
        )

    raise ValueError("Invalid expression")


def calculator(expression: str):

    if len(expression) > 100:
        raise ValueError("Expression too long")

    tree = ast.parse(expression, mode="eval")

    return str(evaluate(tree))


def word_count(text: str):

    return str(len(text.split()))


TOOL_MAP = {
    "calculator": calculator,
    "word_count": word_count
}