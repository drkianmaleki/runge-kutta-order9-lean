/-
Task T13-S1cert (track 13): S1cert: order exactly 9 on 13 stages, with its 9(7) and 9(8) pairs
Claim: Spec13.Member_S1cert
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Spec13.Members
import RK.Extra.S1cert

set_option autoImplicit false

namespace T13_S1cert
open RK

-- BEGIN of the proposed text
/-- Proved in `RK/Extra/S1cert.lean`, the package of 19 December 2026. -/
theorem main : Spec13.Member_S1cert := RK.S1cert.complete
-- END of the proposed text

end T13_S1cert
