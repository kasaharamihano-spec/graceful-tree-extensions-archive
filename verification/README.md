# Exact depths for repeated two-edge extensions

## Reproduction

Use CPython 3.10 or later with assertions enabled. In this directory run

    python3 -B verify.py

This reruns the three computations used in the proof, checks their complete JSON outputs against the saved outputs and checks the exact affine rows, including their parameter bounds. It verifies integrity of the supplementary solver record without launching Z3 or Node.js. On Windows the equivalent command is `py -3 -B verify.py`.

To repeat the optional cross-check on a Linux system providing the shared library libz3.so.4, run

    python3 -B verify.py --z3

The reference run used CPython 3.12.16 and Z3 4.13.3.0. Each SMT query has a 90 s limit. A timeout, unknown answer or disagreement fails the optional test. To inspect the eleven input problems without a Z3 installation use

    python3 -B collision.py --emit queries

A solver can read each exported .smt2 file directly. The expected responses are in evidence/collision/stdout.txt. No network service, private data file, notebook state or random seed is needed for reproduction.

## Uniform reset cost, 19 December revision

For the literal enumeration of all support derangements in Table 4, run `node gtc-six-label-check.js` or `python3 -B verify.py --node`. The recorded version is Node.js 24.24.0. With Node.js and the Z3 shared library both available, run `python3 -B verify.py --node --z3`. The default Python run already computes the lower bound with a separate search in cost.py.

The source tree has exactly ten vertices. After the j-th insertion it has m=10+2j vertices. Only the initial names are normalized. The scripts retain arm identities, do not sort leaves at reset time and include even the unchanged labeling among candidates. Both implementations use unrestricted ordered insertion slots after the reset. The columns in rows are source count, candidate count, graceful count (both per source, then summed), maximum further depth. Each frontier_sizes array in the Python result begins with the set of all graceful resets from that source and ends with an empty set. No valid reset moving at most five labels has a four-step continuation. There is a six-change witness at depth two. Together with the all-n upper bound in Table 3, this determines the least uniform bound. It does not give a lower bound for any individual n greater than ten.

* gtc-six-label-check.js was imported unchanged from the project's six-label addendum. It loops over supports of size 0 through 5 and every fixed-point-free permutation of their labels. It computes the 931,395 candidate count by explicit iteration. The JavaScript set check works because every candidate is a permutation and there are exactly m-1 edges. It also tests the six-change witness at n=10.
* cost.py constructs graceful labelings by assigning distinct ranks one vertex at a time. A repeated edge difference cannot be repaired by later assignments. A yet unassigned vertex whose old rank is taken must move, yielding a lower bound on total changes. No other branch is discarded. The candidate count in this version is the combinatorial total before pruning. Every graceful candidate is identified by search. A different insertion test uses two indicator functions. The initial 1,152 named labelings reduce to 24 via complementation and the four leaf names. Both searches found the same 311 successful source-reset pairs. They are two computational approaches by AI, not independent peer review.

## Objects and conventions

The root R belongs to the initial tree. Its distinguished edges are HA, AB, BR, AC, CD. There are n-6 ordinary leaves at H. Every new arm adds R-u and u-v. Old vertices, including all previously added ones, keep their rank order within each insertion. No intermediate one-vertex labeling is required. At each layer t, M = n-1+2t. An insertion pair is ordered (middle, tip) in the new labeling. A reset changes the labeling of the same current tree once, between insertions.

* prefix.py is the main parametric computation. It produces every surviving description at depths 0, 1 and 2, with n an unbounded integer at least 10. It does not prune against the proposed answer. A family is [order, forms, inequalities]. Form 0 is M. Other forms have indices 1,2,... for H,A,B,R,C,D,u1,v1,... . Each row [a,b,c,...] denotes a+b*x+c*y+... with integer variables shared by the description. An inequality requires a row to be nonnegative. The last step of interpreting F uses x=n-1. For G it uses x=q+1. Empty output for a center means there is no such normalized state. A count of descriptions does not count labelings.
* direct.py does not use the symbolic representation. It rebuilds every vertex and edge. Stored labels are ordered H,A,B,R,C,D, then ordinary leaves, then chronological (u,v) pairs. For F a bound proved in the paper reduces all orders to n=10. For G at q=2 and q=3 the test follows the unique admissible choices to the first empty level. Across those seven states it checks 2,560 ordered pairs. Other tests are illustrations of the two reset constructions and the G formula. They never substitute for the induction.
* collision.py is an alternative encoding using edge collisions and deletion of the last two ranks. Its symbolic vertex names 0,1,3,7,8,9 mean H,A,B,R,C,D. Pairs use 10,11 then 12,13 and so on. These are identifiers, not labels. Nine negative queries ask for initially forbidden centers (three), prefixes outside F and G (two), initial adjacent pairs (two), a third step from F (one), and a different third step from G for n>=18 (one). Two satisfiable controls test F and G. Solvers were not asked for proof certificates.
* contracts and evidence contain the exact domains, code hashes, outputs, limits, timings and observed runtime data. The evidence manifests refer to the source directory by relative paths. The code and integer reductions require human mathematical review. There is no formal proof in a theorem prover here.

To read the raw outputs, run any of the four Python computation scripts directly, without flags. The output is JSON. Script inputs are local and no results are overwritten. The source tree and upper bound are also described in the manuscript. The original project archive and unrelated research are unnecessary.
