import ast
from src.utils import MAX_FUNC_LENGTH, MAX_PARAMS, BAD_VAR_NAMES

def analyze_code(file_path):
    with open(file_path, "r") as f:
        code = f.read()

    return analyze_code_string(code)

def analyze_code_string(code):
    tree = ast.parse(code)
    issues = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if len(node.body) > MAX_FUNC_LENGTH:
                issues.append(f"Function '{node.name}' is too long")

            if len(node.args.args) > MAX_PARAMS:
                issues.append(f"Function '{node.name}' has too many parameters")

            if not ast.get_docstring(node):
                issues.append(f"Function '{node.name}' has no docstring")

        if isinstance(node, ast.Name) and node.id in BAD_VAR_NAMES:
            issues.append(f"Poor variable name used: '{node.id}'")

    return issues, tree
