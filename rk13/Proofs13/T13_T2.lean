/-
Task T13-T2 (track 13): T2: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_T2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.T2

set_option autoImplicit false

namespace T13_T2
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/T2.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_T2 := RK.T2.complete
-- END of the proposed text

end T13_T2
