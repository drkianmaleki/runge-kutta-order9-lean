/-
Task T13-S6 (track 13): S6: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_S6
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.S6

set_option autoImplicit false

namespace T13_S6
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/S6.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_S6 := RK.S6.complete
-- END of the proposed text

end T13_S6
