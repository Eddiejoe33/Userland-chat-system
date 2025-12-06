import re

with open('email_reminder_bot.py', 'r') as f:
    lines = f.readlines()

# Fix line 19 specifically (adjust if needed)
fixed_lines = []
for i, line in enumerate(lines, 1):
    if i == 19:
        # Remove leading spaces, but keep at function level
        fixed_line = line.lstrip()
        # Add 4 spaces for function indentation
        fixed_lines.append('    ' + fixed_line)
    else:
        fixed_lines.append(line)

with open('email_reminder_bot.py', 'w') as f:
    f.writelines(fixed_lines)

print("Fixed indentation on line 19")
