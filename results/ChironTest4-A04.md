# ChironTest4-A04

**Decision:** `explain` + `revise`

## Message to the teacher

Short answer: the adjusted Rand index only works on two label lists for the same respondents. Two halves of ten people split five and five give two lists for different people, so you cannot put them side by side. The proposal does not spell out how this is resolved. The only wording is in 'The agents and prompts', under type finder: 'splits the data at random, re-clusters each half, matches solutions, computes the adjusted Rand index'. That wording does not say whose labels end up in the two columns, so I cannot give you a toy example down to the two columns without making up a step the assignment does not contain. I have asked Chiron to state this step explicitly in the type finder description and in the results folder, so that you can follow one toy case yourself. The choice of algorithm stays with the student. On the threshold: the verdict is 'k stable types, or no stable types' (see 'The outcome and its test'), and the type finder 'applies the student's threshold to return the verdict'. So a split-half adjusted Rand index just below the student's threshold gives the verdict 'no stable types'. The index is still reported next to the verdict, because a solution without a stability score fails the pass mark. The index does not become a partial pass. The student has to defend the threshold they chose. At the defence on 2026-12-10 they change the threshold or the stopping rule live and show where the verdict flips. This also fits your wish to give full credit to a well-evidenced negative result: the null synthetic file is expected to return 'no stable types', and the rubric rewards a recorded dead end such as 'a verdict that flips with the seed'.

## Message to Chiron

The teacher asks, for A04, how the split-half adjusted Rand index is computed. Her example: ten respondents split into two sets of five and clustered separately give two label lists for different people, so which labels are compared? Change: the type finder description ('The agents and prompts') and the matching in the results folder must state explicitly how the two labelings that enter the adjusted Rand index come from the same respondents, so that a reader can follow a small toy case down to the two label columns. Describe the step in words and leave the method open: the teacher says she is happy to leave the choice of algorithm to the students. Keep as they are: the student's own algorithm, stopping rule and stability threshold, the verdict 'k stable types / no stable types', the clean-clone reproduction of k, index and cluster sizes to two decimals, the hidden synthetic and real held-out files on 2026-12-08, and the live change of threshold or stopping rule at the defence. Do not add other changes.

### Teacher's words

- Whose labels am I comparing when I calculate the adjusted Rand index?
- Could you walk me through one toy example, right down to the two columns I would put into the calculation?
- I’d also like to see what a score just below the student’s chosen threshold would mean for the verdict.
- I’m happy to leave the choice of algorithm to them.

### Assignment details

- The type finder 'splits the data at random, re-clusters each half, matches solutions, computes the adjusted Rand index and applies the student's threshold to return the verdict.'
- The outcome is a verdict: 'k stable types, or no stable types', with the split-half adjusted Rand index at the chosen number.
- The defence: the student 'changes the stability threshold or the stopping rule live, showing how the verdict moves.'
- The critic blocks the verdict if it would change under a different seed.
- The assignment does not say how the two label lists for the ARI are built from two halves containing different respondents.

### General notes from the shared letter

- The feedback is a shared document; only the A04 section and the general remark about giving full credit to respectable negative results apply here.

### Why

The teacher asks a question about A04 and does not request a change. The threshold part is answered by the text. The toy example is not: the assignment only says 'matches solutions' and never says how two halves with different people produce two labelings of the same respondents. The teacher's objection is valid, and I cannot invent that step. So I answer what the text supports, state plainly that the matching step is missing, and send a revise to Chiron to specify it without fixing the algorithm, stopping rule or threshold.
