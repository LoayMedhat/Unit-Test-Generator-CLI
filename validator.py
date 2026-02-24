import ast
def validate_functions(source_code: str) -> bool:

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return False
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    if len(functions) != 1:
        return False
    return True