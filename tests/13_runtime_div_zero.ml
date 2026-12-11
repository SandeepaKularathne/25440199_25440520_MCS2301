# Runtime error: division by zero
# expect ast: (/ (neg 7) (- 3 3))
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
-7 / (3 - 3)
