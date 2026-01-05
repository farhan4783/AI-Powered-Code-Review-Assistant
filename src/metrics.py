import ast

def get_metrics(tree):
    functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    return {
        "function_count": len(functions),
        "total_lines": len(tree.body)
    }
