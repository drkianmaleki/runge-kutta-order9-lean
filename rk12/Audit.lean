/-
Which axioms each of the 38 closed theorems rests on.
Run it after `lake build Closed12`, with:  lake env lean Audit.lean
Expected for every theorem: only `propext`, `Classical.choice` and `Quot.sound`, the three standard axioms of Lean, or fewer.
No `sorryAx` (an unfinished proof) and no `Lean.ofReduceBool` (a proof by compiled code) may appear.
-/
import Closed12

#print axioms Closed12.T12_0_1
#print axioms Closed12.T12_0_2
#print axioms Closed12.T12_7_2
#print axioms Closed12.T12_2_3
#print axioms Closed12.T12_2_4
#print axioms Closed12.T12_2_5
#print axioms Closed12.T12_4_1
#print axioms Closed12.T12_4_3
#print axioms Closed12.T12_3_4
#print axioms Closed12.T12_3_5
#print axioms Closed12.T12_3_1
#print axioms Closed12.T12_3_2
#print axioms Closed12.T12_3_3
#print axioms Closed12.T12_4_4
#print axioms Closed12.T12_5_3
#print axioms Closed12.T12_3_7
#print axioms Closed12.T12_5_2
#print axioms Closed12.T12_5_4
#print axioms Closed12.T12_3_8
#print axioms Closed12.T12_5_5
#print axioms Closed12.T12_5_6
#print axioms Closed12.T12_5_7
#print axioms Closed12.T12_5_1
#print axioms Closed12.T12_6_4
#print axioms Closed12.T12_6_2
#print axioms Closed12.T12_6_3
#print axioms Closed12.T12_6_5
#print axioms Closed12.T12_6_6
#print axioms Closed12.T12_6_7
#print axioms Closed12.T12_6_8
#print axioms Closed12.T12_6_9
#print axioms Closed12.T12_6_10
#print axioms Closed12.T12_6_11
#print axioms Closed12.T12_6_1
#print axioms Closed12.T12_7_1
#print axioms Closed12.T12_1_3
#print axioms Closed12.T12_1_1
#print axioms Closed12.T12_1_2
