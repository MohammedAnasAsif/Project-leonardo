# Research desk · December 21, 2026

## When should a robot get a second try?

Rui Li, Zexin He, Chengkai Jin, Zhi Hou and Xingang Pan, [AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning](https://arxiv.org/abs/2612.31345v1). Nanyang Technological University and ACE Robotics. December 18, 2026 arXiv preprint. [Paper](https://arxiv.org/pdf/2612.31345v1).

**The idea.** Imagine a robot that drops a carton at the end of a long sequence. The first error might have happened when it estimated where the tray was. In simulation the researchers can rewind to that earlier decision. A second model examines the images, tool history and hidden simulator state. It suggests a recovery. The researchers keep successful retries and remove the hint from the training input. See Figure 2 and section III.C.

**What changes the result?** On LIBERO-PRO, Table III reports 77.1% with the expanded tools, 78.3% after adding failure replay, and 80.9% with reflection. The last step adds 2.6 percentage points over replay alone. These are means across the Task and Position settings. The paper uses ten seeds per evaluation task. Table III gives no interval for that difference. The gains cannot all be attributed to the hint.

**The physical test.** Section IV.E and Table VII show 5, 4, 3, 2 and 3 successes in five attempts per task. That gives 17/25 = 68% on the single-arm setup. PEAR completed 6/25 = 24%. These are five specific tasks on one platform. One extra success changes the pooled rate by four percentage points. The separate two-arm experiment has a different denominator. Do not pool it or use the simulated 80.9% as a physical success rate.

**Editorial judgment.** The training trick relies on restoring simulator state, a capability the physical robot lacks. The authors acknowledge limited action diversity and privileged training information in section V. The physical comparison tests whole systems. It does not isolate reflection. The paper reports results that we have not reproduced.

## Copy under review

**LinkedIn**

When a robot misses the tray, which part of the task should it practice again?

In a December preprint, the AuroRUA team tried rewinding a simulation to the decision that likely caused the failure. A second model inspected the sequence and suggested a correction. Successful retries became training examples, with the hints removed.

The most useful comparison for me is in Table III. Replaying failures reached 78.3% on LIBERO-PRO. Adding guidance reached 80.9%. That 2.6-point difference is worth investigating. The table doesn’t give an uncertainty interval.

A physical arm also completed 17 of 25 trials across five tasks. That tests the whole system. It leaves an important engineering question open. How much of the benefit survives when you can’t restore the scene?

Li et al., December 18, 2026 preprint https://arxiv.org/abs/2612.31345v1

**X**

1/ A failed robot grasp can start with a bad estimate several steps earlier. AuroRUA trains on second attempts in simulation, starting near the suspected mistake. https://arxiv.org/abs/2612.31345v1

2/ An audit model can see hidden simulator state and video. It guides the retry. If the retry works, the hint comes out before training. That distinction matters when asking what the robot can do on its own.

3/ Table III reports 78.3% with failure replay and 80.9% with reflection on LIBERO-PRO. The separate physical single-arm test had 17 successes in 25 trials. There’s no physical rewind button. Both results need their own context.

**Threads**

If you could replay just one decision from a failed attempt, how would you pick it? The AuroRUA team gave an audit model a view of the simulator that the robot normally lacks. Their December preprint makes a good case for studying how we choose what to retry. https://arxiv.org/abs/2612.31345v1

## Visual exploration

The separate chess collage is illustrative artwork for [Discovery of Adversarial Endgame Chess Positions](https://arxiv.org/abs/2612.31237), a different preprint. No reconstructed match or numerical claim is implied. Its research review remains open.

### Instagram caption for the robotics carousel

A robot drops a carton. Did the mistake happen at release, or when it first located the tray?

The AuroRUA researchers tried recovering from the earlier decision in simulation. They kept successful retries and removed the hints from the training examples. In a separate physical test, the single arm completed 17 of 25 attempts. Those trials involved five specific tasks, judged by an operator under time limits. They tell us about the system as a whole.

Li, He, Jin, Hou and Pan · AuroRUA · December 18, 2026 preprint
https://arxiv.org/abs/2612.31345v1

The cover is a synthetic illustration. The carton is an explanatory example. Figures use Tables III and VII.
