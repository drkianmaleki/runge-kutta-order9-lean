/-
Which axioms each of the 21 closed theorems rests on.
Run it after `lake build Closed13`, with:  lake env lean Audit.lean
Expected for every theorem: only `propext`, `Classical.choice` and `Quot.sound`, the three standard axioms of Lean, or fewer.
No `sorryAx` (an unfinished proof) and no `Lean.ofReduceBool` (a proof by compiled code) may appear.
-/
import Closed13

#print axioms Closed13.T13_001
#print axioms Closed13.T13_002
#print axioms Closed13.T13_S1
#print axioms Closed13.T13_S1cert
#print axioms Closed13.T13_EQ1
#print axioms Closed13.T13_W2
#print axioms Closed13.T13_S6
#print axioms Closed13.T13_N1
#print axioms Closed13.T13_T1
#print axioms Closed13.T13_T2
#print axioms Closed13.T13_T3
#print axioms Closed13.T13_H1
#print axioms Closed13.T13_H2
#print axioms Closed13.T13_H2eq
#print axioms Closed13.T13_DT1
#print axioms Closed13.T13_R4
#print axioms Closed13.T13_X4
#print axioms Closed13.T13_C4
#print axioms Closed13.T13_E5
#print axioms Closed13.T13_R5
#print axioms Closed13.T13_X5
