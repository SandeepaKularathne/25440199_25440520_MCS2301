# Task 1 Construct B test sentence: unary minus -e (d2 = 0)
# expect ast: (* (neg (^ 2 2)) 3)
# expect check: OK
# expect static: -12
# expect dynamic: -12
- 2 ^ 2 * 3
