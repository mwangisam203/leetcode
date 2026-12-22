def validPar(s):
    stack = []

    pairs = {")" : "(", "}" : "{", "]" : "[]"}

    for c in s:
        if c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False

            else:
                stack.append(c)

        return len(stack) == 0
        #return True if len(stack) == 0 else False

print(validPar(s=['(', ')', '{', '}', '[' ']']))


