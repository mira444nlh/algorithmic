from algorithmic import Stack
from algorithmic.gcd import gcd_iterative, gcd_recursive

st = Stack()
print(st)
st.push(1)
st.push(2)
print(st)

print(gcd_iterative(5, 12))
print(gcd_iterative(18, 12))
print(gcd_recursive(45,27))
print(gcd_recursive(45,270))
print(gcd_recursive(41,270))
