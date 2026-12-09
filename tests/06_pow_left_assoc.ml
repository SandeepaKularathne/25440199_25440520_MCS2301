# Task 1 test sentence: left-associative ^ (d1 = 9)
# expect ast: (- (- (^ (^ 2 3) 2) 4) (* 1 9))
# expect check: OK
# expect static: 51
# expect dynamic: 51
2 ^ 3 ^ 2 - 4 - 1 * 9
