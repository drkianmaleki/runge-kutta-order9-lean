/-
Task T13-T1 (track 13): T1: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_T1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.T1

set_option autoImplicit false

namespace T13_T1
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/T1.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_T1 := RK.T1.complete
-- END of the proposed text

end T13_T1
