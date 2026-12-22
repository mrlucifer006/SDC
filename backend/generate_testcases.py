import json
import ast
import itertools

def gate1(input_str):
    lines = input_str.strip().split('\n')
    k = int(lines[0].strip())
    arr = list(map(int, lines[1].strip().split()))
    n = len(arr)
    for i in range(n):
        for j in range(i+1, n):
            if arr[i] + arr[j] == k:
                return f"{i} {j}"
    return ""

def gate2(input_str):
    s = input_str.strip()
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != pairs[char]:
                return "NO"
            stack.pop()
    return "YES" if not stack else "NO"

def gate3(input_str):
    arr = list(map(int, input_str.strip().split()))
    if not arr: return "0"
    n = len(arr)
    max_sum = -float('inf')
    for i in range(n):
        curr_sum = 0
        for j in range(i, n):
            curr_sum += arr[j]
            max_sum = max(max_sum, curr_sum)
    return str(max_sum)

def gate4(input_str):
    s = input_str.strip()
    if not s: return ""
    perms = [''.join(p) for p in itertools.permutations(s)]
    perms.sort()
    return " ".join(perms)

def gate5(input_str):
    s = input_str.strip()
    if not s: return "0"
    n = int(s)
    
    def solve(row, cols, diags1, diags2):
        if row == n:
            return 1
        count = 0
        for col in range(n):
            if col in cols or (row - col) in diags1 or (row + col) in diags2:
                continue
            cols.add(col)
            diags1.add(row - col)
            diags2.add(row + col)
            count += solve(row + 1, cols, diags1, diags2)
            cols.remove(col)
            diags1.remove(row - col)
            diags2.remove(row + col)
        return count
        
    return str(solve(0, set(), set(), set()))

funcs = [gate1, gate2, gate3, gate4, gate5]

with open('database.py', 'r') as f:
    lines = f.readlines()

new_lines = []
gate_idx = -1
in_hidden_output = False

inputs_for_gates = [
    [
        "100\n10 25 75 40 90",
        "6\n3 3",
        "-4\n-1 -3 5 2",
        "0\n0 4 3 0",
        "18\n2 4 9 6 12",
        "10\n5 5 5 5"
    ],
    [
        "{[(])}",
        "",
        "(",
        ")",
        "(((((())))))",
        "{[]}()",
        "([)]",
        "{{{{"
    ],
    [
        "-1 -2 -3 -4",
        "5",
        "-5",
        "1 2 3 4 5",
        "0 0 0 0",
        "-2 -1 -3 -4 -1 -2 -1 -5 -4",
        "4 -1 2 1 -5 4"
    ],
    [
        "a",
        "ab",
        "abcd"
    ],
    [
        "1",
        "5",
        "8",
        "9"
    ]
]

for line in lines:
    if 'hidden_input=json.dumps([' in line:
        gate_idx += 1
        new_lines.append(line)
        continue
        
    if 'hidden_output=json.dumps([' in line:
        in_hidden_output = True
        new_lines.append(line)
        
        correct_outputs = [funcs[gate_idx](inp) for inp in inputs_for_gates[gate_idx]]
        
        for j, out in enumerate(correct_outputs):
            if j < len(correct_outputs) - 1:
                new_lines.append(f'                        "{out}",\n')
            else:
                new_lines.append(f'                        "{out}"\n')
        continue
        
    if in_hidden_output:
        if ']),' in line:
            in_hidden_output = False
            new_lines.append(line)
        continue
        
    new_lines.append(line)

with open('database.py', 'w') as f:
    f.writelines(new_lines)
print("Successfully regenerated database.py")
