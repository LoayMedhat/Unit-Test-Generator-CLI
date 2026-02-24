import ast
import re
import io
import tokenize


def _strip_comments(source_code: str) -> str:
    """
    Remove all comments from Python source code using the tokenizer.
    Preserves code structure and string literals.
    """
    result = []
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source_code).readline)
        for tok_type, tok_string, start, end, line in tokens:
            if tok_type == tokenize.COMMENT:
                continue
            result.append((tok_type, tok_string, start, end, line))
        return tokenize.untokenize(result)
    except tokenize.TokenError:
        # Fallback: use regex to strip line comments
        return re.sub(r'#[^\n]*', '', source_code)


def _strip_docstrings(source_code: str) -> str:

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return source_code

    docstring_lines: set[int] = set()

    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if (
                node.body
                and isinstance(node.body[0], ast.Expr)
                and isinstance(node.body[0].value, (ast.Constant,))
                and isinstance(node.body[0].value.value, str)
            ):
                docstring_node = node.body[0]
                for line_no in range(docstring_node.lineno, docstring_node.end_lineno + 1):
                    docstring_lines.add(line_no)

    if not docstring_lines:
        return source_code

    lines = source_code.splitlines(keepends=True)
    result_lines = []
    for i, line in enumerate(lines, start=1):
        if i in docstring_lines:
            if i == min(docstring_lines):
                result_lines.append("    pass\n")
        else:
            result_lines.append(line)

    return "".join(result_lines)


# Injection patterns
INJECTION_PATTERNS = [
    re.compile(r'ignore\s+(all\s+)?(previous|above|prior)\s+(instructions|prompts|context)', re.IGNORECASE),
    re.compile(r'(system|assistant|user)\s*:', re.IGNORECASE),
    re.compile(r'you\s+are\s+(now|a|an)\s+', re.IGNORECASE),
    re.compile(r'forget\s+(everything|all|your)', re.IGNORECASE),
    re.compile(r'new\s+instructions?\s*:', re.IGNORECASE),
    re.compile(r'override\s+(system|prompt|instructions)', re.IGNORECASE),
    re.compile(r'disregard\s+(all|previous|above|prior)', re.IGNORECASE),
    re.compile(r'pretend\s+(you|to\s+be)', re.IGNORECASE),
    re.compile(r'act\s+as\s+(if|a|an)', re.IGNORECASE),
    re.compile(r'do\s+not\s+generate\s+tests', re.IGNORECASE),
    re.compile(r'instead\s+(of|,)\s*(generate|write|output|return)', re.IGNORECASE),
]


def _neutralize_injection_patterns(source_code: str) -> str:
    for pattern in INJECTION_PATTERNS:
        source_code = pattern.sub('[REDACTED]', source_code)
    return source_code


def sanitize_source(source_code: str) -> str:
    code = _strip_comments(source_code)
    code = _strip_docstrings(code)
    code = _neutralize_injection_patterns(code)
    return code.strip()
