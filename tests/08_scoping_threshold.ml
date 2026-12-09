# Original scoping test 1: static vs dynamic scoping with <= and bool !=
# expect ast: (let base 100 (fun total x (+ x base) (let base 20 (if (!= (<= (call total 15) 50) true) (call total 15) 50))))
# expect check: OK
# expect static: 115
# expect dynamic: 50
let base = 100 in
let fun total(x) = x + base in
let base = 20 in
if (total(15) <= 50) != true then total(15) else 50
