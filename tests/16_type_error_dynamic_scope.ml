# Regression test: dynamic scoping must not let a bool reach integer +
# expect ast: (let b 1 (fun f x (+ x b) (let b true (call f 1))))
# expect check: OK
# expect static: 2
# expect dynamic: TYPE ERROR
let b = 1 in
let fun f(x) = x + b in
let b = true in
f(1)
