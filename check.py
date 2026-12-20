# Inputs are ordered from most to least significant bit.
from itertools import product
cases = {
  3: (3, [3,4,5,6,7], [], lambda a,b,c: a or b*c),
  4: (3, [2,3,6], [], lambda a,b,c: (not a)*b or b*(not c)),
  5: (3, [1,2,3,5,7], [], lambda a,b,c: c or (not a)*b),
  6: (3, [0,2,4,6,7], [], lambda a,b,c: not c or a*b),
  7: (4, [0,1,2,3,8,9,10,11], [], lambda a,b,c,d: not b),
  8: (4, range(1,16,2), [], lambda a,b,c,d: d),
  9: (4, [0,2,3,6,7,8,10,11,14,15], [], lambda a,b,c,d: c or not (b or d)),
  10: (4, [4,5,6,7,12,13,14,15], [], lambda a,b,c,d: b),
  11: (4, [1,3,7,9,11,15], [0,2,5,8,10], lambda a,b,c,d: not b or c*d),
  12: (4, [0,2,8,10,11,14,15], [1,3,9,13], lambda a,b,c,d: not b or a*c),
  14: (4, [2,3,6,7,10,11,14,15], [], lambda a,b,c,d: c),
  15: (4, [0,1,2,3,8,9], range(10,16), lambda a,b,c,d: not b),
  22: (3, [1,2,5,7], [], lambda a,b,c: [c,not c,c,c][2*a+b]),
  29: (4, [7,11,13,14,15], [], lambda a,b,c,d: a*b*c or a*b*d or a*c*d or b*c*d)
}
for q,(n,ones,dc,fn) in cases.items():
    for i,bits in enumerate(product([0,1],repeat=n)):
        if i not in dc:
            assert bool(fn(*bits)) == (i in ones), (q,i)
    print('Q', q, 'PASS')
