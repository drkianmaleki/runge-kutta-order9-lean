/-
Every claim of track 13 that is proved together with everything it uses, stated without hypotheses.
Written by tools/judge.py. Do not edit: the judge writes it again.
-/
import Proofs13.T13_001
import Proofs13.T13_002
import Proofs13.T13_S1
import Proofs13.T13_S1cert
import Proofs13.T13_EQ1
import Proofs13.T13_W2
import Proofs13.T13_S6
import Proofs13.T13_N1
import Proofs13.T13_T1
import Proofs13.T13_T2
import Proofs13.T13_T3
import Proofs13.T13_H1
import Proofs13.T13_H2
import Proofs13.T13_H2eq
import Proofs13.T13_DT1
import Proofs13.T13_R4
import Proofs13.T13_X4
import Proofs13.T13_C4
import Proofs13.T13_E5
import Proofs13.T13_R5
import Proofs13.T13_X5

namespace Closed13

/-- T13-001: every method of order p + 2 carries a second formula of order p on its own stages -/
theorem T13_001 : RK.FreePairStatement := _root_.T13_001.main

/-- T13-002: one extra stage gives a 9(8) pair, by a closed formula -/
theorem T13_002 : RK.Pair98Statement := _root_.T13_002.main

/-- T13-S1: S1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_S1 : Spec13.Member_S1 := _root_.T13_S1.main

/-- T13-S1cert: S1cert: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_S1cert : Spec13.Member_S1cert := _root_.T13_S1cert.main

/-- T13-EQ1: EQ1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_EQ1 : Spec13.Member_EQ1 := _root_.T13_EQ1.main

/-- T13-W2: W2: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_W2 : Spec13.Member_W2 := _root_.T13_W2.main

/-- T13-S6: S6: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_S6 : Spec13.Member_S6 := _root_.T13_S6.main

/-- T13-N1: N1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_N1 : Spec13.Member_N1 := _root_.T13_N1.main

/-- T13-T1: T1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_T1 : Spec13.Member_T1 := _root_.T13_T1.main

/-- T13-T2: T2: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_T2 : Spec13.Member_T2 := _root_.T13_T2.main

/-- T13-T3: T3: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_T3 : Spec13.Member_T3 := _root_.T13_T3.main

/-- T13-H1: H1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_H1 : Spec13.Member_H1 := _root_.T13_H1.main

/-- T13-H2: H2: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_H2 : Spec13.Member_H2 := _root_.T13_H2.main

/-- T13-H2eq: H2eq: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_H2eq : Spec13.Member_H2eq := _root_.T13_H2eq.main

/-- T13-DT1: DT1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_DT1 : Spec13.Member_DT1 := _root_.T13_DT1.main

/-- T13-R4: R4: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_R4 : Spec13.Member_R4 := _root_.T13_R4.main

/-- T13-X4: X4: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_X4 : Spec13.Member_X4 := _root_.T13_X4.main

/-- T13-C4: C4: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_C4 : Spec13.Member_C4 := _root_.T13_C4.main

/-- T13-E5: E5: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_E5 : Spec13.Member_E5 := _root_.T13_E5.main

/-- T13-R5: R5: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_R5 : Spec13.Member_R5 := _root_.T13_R5.main

/-- T13-X5: X5: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs -/
theorem T13_X5 : Spec13.Member_X5 := _root_.T13_X5.main

end Closed13
