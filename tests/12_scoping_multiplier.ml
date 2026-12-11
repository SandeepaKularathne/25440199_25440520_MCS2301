# Original scoping test 2: static vs dynamic scoping with unary minus and !=
# expect ast: (let factor 4 (fun apply x (* (neg x) factor) (let factor (neg 2) (if (!= (call apply 3) (neg 12)) (call apply 3) factor))))
# expect check: OK
# expect static: -2
# expect dynamic: 6
let factor = 4 in
let fun apply(x) = -x * factor in
let factor = -2 in
if apply(3) != -12 then apply(3) else factor
