/-
Every claim of track 12 that is proved together with everything it uses, stated without hypotheses.
Written by tools/judge.py. Do not edit: the judge writes it again.
-/
import Proofs12.T12_0_1
import Proofs12.T12_0_2
import Proofs12.T12_7_2
import Proofs12.T12_2_3
import Proofs12.T12_2_4
import Proofs12.T12_2_5
import Proofs12.T12_4_1
import Proofs12.T12_4_3
import Proofs12.T12_3_4
import Proofs12.T12_3_5
import Proofs12.T12_3_1
import Proofs12.T12_3_2
import Proofs12.T12_3_3
import Proofs12.T12_4_4
import Proofs12.T12_5_3
import Proofs12.T12_3_7
import Proofs12.T12_5_2
import Proofs12.T12_5_4
import Proofs12.T12_3_8
import Proofs12.T12_5_5
import Proofs12.T12_5_6
import Proofs12.T12_5_7
import Proofs12.T12_5_1
import Proofs12.T12_6_4
import Proofs12.T12_6_2
import Proofs12.T12_6_3
import Proofs12.T12_6_5
import Proofs12.T12_6_6
import Proofs12.T12_6_7
import Proofs12.T12_6_8
import Proofs12.T12_6_9
import Proofs12.T12_6_10
import Proofs12.T12_6_11
import Proofs12.T12_6_1
import Proofs12.T12_7_1
import Proofs12.T12_1_3
import Proofs12.T12_1_1
import Proofs12.T12_1_2

namespace Closed12

/-- T12-0.1: the two definitions of order agree: lists of rationals (track 13) and real matrices (track 12) -/
theorem T12_0_1 : Blueprint12.C0_1 := _root_.T12_0_1.main

/-- T12-0.2: S1 is explicit and has order 9 in the sense of track 12, so the definition can be satisfied -/
theorem T12_0_2 : Blueprint12.C0_2 := _root_.T12_0_2.main Closed12.T12_0_1

/-- T12-7.2: merging equal rows, deleting a last stage of weight 0 -/
theorem T12_7_2 : Blueprint12.C7_2 := _root_.T12_7_2.main

/-- T12-2.3: first properties of the spaces E_j and D_j -/
theorem T12_2_3 : Blueprint12.C2_3 := _root_.T12_2_3.main

/-- T12-2.4: the annihilators N_j -/
theorem T12_2_4 : Blueprint12.C2_4 := _root_.T12_2_4.main Closed12.T12_2_3

/-- T12-2.5: the adjoint rows lie in the annihilators -/
theorem T12_2_5 : Blueprint12.C2_5 := _root_.T12_2_5.main

/-- T12-4.1: the row b Theta is not in an invariant space of rows that kill 1 -/
theorem T12_4_1 : Blueprint12.C4_1 := _root_.T12_4_1.main

/-- T12-4.3: strict growth of E_0, ..., E_(p-2) -/
theorem T12_4_3 : Blueprint12.C4_3 := _root_.T12_4_3.main Closed12.T12_2_3 Closed12.T12_2_4 Closed12.T12_2_5 Closed12.T12_4_1

/-- T12-3.4: stagnation: D_j = D_(j+1) puts c into D_j -/
theorem T12_3_4 : Blueprint12.C3_4 := _root_.T12_3_4.main Closed12.T12_2_3

/-- T12-3.5: the defect spaces grow strictly -/
theorem T12_3_5 : Blueprint12.C3_5 := _root_.T12_3_5.main Closed12.T12_3_4 Closed12.T12_2_3

/-- T12-3.1: the quartic R: moments, uniqueness, roots, no ratio 3:4 -/
theorem T12_3_1 : Blueprint12.C3_1 := _root_.T12_3_1.main

/-- T12-3.2: consequences of quadrature -/
theorem T12_3_2 : Blueprint12.C3_2 := _root_.T12_3_2.main Closed12.T12_2_3 Closed12.T12_3_1

/-- T12-3.3: the count: dim E_j = dim D_j + (j + 1) - pi_j -/
theorem T12_3_3 : Blueprint12.C3_3 := _root_.T12_3_3.main Closed12.T12_2_3 Closed12.T12_3_2

/-- T12-4.4: dim E_7 is at least 11, and what equality forces -/
theorem T12_4_4 : Blueprint12.C4_4 := _root_.T12_4_4.main Closed12.T12_3_5 Closed12.T12_3_3 Closed12.T12_4_3

/-- T12-5.3: four or more node values on T -/
theorem T12_5_3 : Blueprint12.C5_3 := _root_.T12_5_3.main Closed12.T12_2_3 Closed12.T12_3_1 Closed12.T12_3_2

/-- T12-3.7: D_3 and D_4 are onto at the first stages -/
theorem T12_3_7 : Blueprint12.C3_7 := _root_.T12_3_7.main Closed12.T12_2_3

/-- T12-5.2: three moments -/
theorem T12_5_2 : Blueprint12.C5_2 := _root_.T12_5_2.main

/-- T12-5.4: Lemma K.3 -/
theorem T12_5_4 : Blueprint12.C5_4 := _root_.T12_5_4.main Closed12.T12_2_3 Closed12.T12_3_7 Closed12.T12_5_2

/-- T12-3.8: elements of D_4 are determined by the stages 2, 3, 4 -/
theorem T12_3_8 : Blueprint12.C3_8 := _root_.T12_3_8.main Closed12.T12_3_7

/-- T12-5.5: Lemma (C) -/
theorem T12_5_5 : Blueprint12.C5_5 := _root_.T12_5_5.main Closed12.T12_2_3 Closed12.T12_3_7 Closed12.T12_3_8 Closed12.T12_5_2

/-- T12-5.6: case (L1) -/
theorem T12_5_6 : Blueprint12.C5_6 := _root_.T12_5_6.main Closed12.T12_2_3 Closed12.T12_3_2

/-- T12-5.7: case (L2) -/
theorem T12_5_7 : Blueprint12.C5_7 := _root_.T12_5_7.main Closed12.T12_2_3 Closed12.T12_3_1 Closed12.T12_3_2

/-- T12-5.1: under (H_K) the defect tau sits on one node value -/
theorem T12_5_1 : Blueprint12.C5_1 := _root_.T12_5_1.main Closed12.T12_2_3 Closed12.T12_5_3 Closed12.T12_5_4 Closed12.T12_3_5 Closed12.T12_5_5 Closed12.T12_5_6 Closed12.T12_5_7

/-- T12-6.4: the four shapes -/
theorem T12_6_4 : Blueprint12.C6_4 := _root_.T12_6_4.main Closed12.T12_2_3 Closed12.T12_3_8

/-- T12-6.2: scaling -/
theorem T12_6_2 : Blueprint12.C6_2 := _root_.T12_6_2.main

/-- T12-6.3: the node lemma -/
theorem T12_6_3 : Blueprint12.C6_3 := _root_.T12_6_3.main Closed12.T12_2_3

/-- T12-6.5: shape (beta) is impossible -/
theorem T12_6_5 : Blueprint12.C6_5 := _root_.T12_6_5.main Closed12.T12_6_2 Closed12.T12_6_4 Closed12.T12_2_3 Closed12.T12_3_8 Closed12.T12_6_3

/-- T12-6.6: shape (alpha 1) is impossible -/
theorem T12_6_6 : Blueprint12.C6_6 := _root_.T12_6_6.main Closed12.T12_6_2 Closed12.T12_6_4 Closed12.T12_2_3 Closed12.T12_3_8 Closed12.T12_6_3

/-- T12-6.7: shape (alpha 2) is impossible -/
theorem T12_6_7 : Blueprint12.C6_7 := _root_.T12_6_7.main Closed12.T12_6_2 Closed12.T12_6_4 Closed12.T12_2_3 Closed12.T12_3_8 Closed12.T12_6_3

/-- T12-6.8: the data of shape (alpha 3) -/
theorem T12_6_8 : Blueprint12.C6_8 := _root_.T12_6_8.main Closed12.T12_6_4 Closed12.T12_2_3 Closed12.T12_3_8

/-- T12-6.9: the row system of shape (alpha 3) -/
theorem T12_6_9 : Blueprint12.C6_9 := _root_.T12_6_9.main Closed12.T12_6_4 Closed12.T12_6_8

/-- T12-6.10: stage 5 in shape (alpha 3): twin or locked -/
theorem T12_6_10 : Blueprint12.C6_10 := _root_.T12_6_10.main Closed12.T12_6_4 Closed12.T12_6_8 Closed12.T12_6_9

/-- T12-6.11: a fifth vector in D_5 -/
theorem T12_6_11 : Blueprint12.C6_11 := _root_.T12_6_11.main Closed12.T12_6_2 Closed12.T12_6_10 Closed12.T12_6_9 Closed12.T12_2_3 Closed12.T12_6_4 Closed12.T12_6_8

/-- T12-6.1: tau on one node value: dim D_5 is at least 5 -/
theorem T12_6_1 : Blueprint12.C6_1 := _root_.T12_6_1.main Closed12.T12_6_4 Closed12.T12_6_5 Closed12.T12_6_6 Closed12.T12_6_7 Closed12.T12_6_11

/-- T12-7.1: no explicit tableau satisfies (H_K) -/
theorem T12_7_1 : Blueprint12.C7_1 := _root_.T12_7_1.main Closed12.T12_3_2 Closed12.T12_3_5 Closed12.T12_5_1 Closed12.T12_6_1

/-- T12-1.3: rows 1 to 6 distinct and c_2 not 0: dim E_7 is at least 12 -/
theorem T12_1_3 : Blueprint12.C1_3 := _root_.T12_1_3.main Closed12.T12_4_4 Closed12.T12_7_1

/-- T12-1.1: an explicit method of order at least 9 has at least 12 stages -/
theorem T12_1_1 : Spec12.LowerBound := _root_.T12_1_1.main Closed12.T12_7_2 Closed12.T12_4_3 Closed12.T12_1_3

/-- T12-1.2: 12 stages: distinct rows, b_12 not 0, E_7 is everything, D(1), c_12 = 1 -/
theorem T12_1_2 : Spec12.TwelveStages := _root_.T12_1_2.main Closed12.T12_7_2 Closed12.T12_1_1 Closed12.T12_1_3 Closed12.T12_2_5

end Closed12
