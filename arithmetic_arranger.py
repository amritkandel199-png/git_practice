def arithmetic_arranger(problems, show_answers=False):
    if len(problems) > 5:
        return "Error: Too many problems."

    top = []
    bottom = []
    dashes = []
    answers = []  # fixed name

    for prob in problems:
        parts = prob.split()
        left, op, right = parts[0], parts[1], parts[2]

        if op not in ['+', '-']:
            return "Error: Operator must be '+' or '-'."

        if not (left.isdigit() and right.isdigit()):
            return "Error: Numbers must only contain digits."

        if len(left) > 4 or len(right) > 4:
            return "Error: Numbers cannot be more than four digits."

        width = max(len(left), len(right)) + 2

        # Build each of the 3 mandatory lines
        top.append(left.rjust(width))
        bottom.append(op + right.rjust(width - 1))
        dashes.append('-' * width)

        # Optional answers line
        if show_answers:
            if op == '+':
                res = int(left) + int(right)
            else:
                res = int(left) - int(right)
            answers.append(str(res).rjust(width))

    # Join columns with 4 spaces
    arranged = '    '.join(top) + '\n' + '    '.join(bottom) + '\n' + '    '.join(dashes)
    if show_answers:
        arranged += '\n' + '    '.join(answers)

    return arranged
