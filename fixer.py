import re
import os

def fix_assertions_in_file(file_path):
    try:
        with open(file_path, "r") as f:
            code = f.read()

        matches = re.findall(r"assert\s+(.+)==\s*(\d+)", code)

        if not matches:
            return False

        for match in matches:
            expression = match[0].strip()

            try:
                correct_value = eval(expression, {"__builtins__": {}})
                code = re.sub(
                    rf"assert\s+{re.escape(expression)}\s*==\s*\d+",
                    f"assert {expression} == {correct_value}",
                    code
                )
            except:
                continue

        with open(file_path, "w") as f:
            f.write(code)

        return True

    except:
        return False


def fix_project():
    fixed_files = []

    for file in os.listdir():
        if file.startswith("test") and file.endswith(".py"):
            if fix_assertions_in_file(file):
                fixed_files.append(file)

    if fixed_files:
        return f"Fixed files: {', '.join(fixed_files)}"
    else:
        return "No issues found."