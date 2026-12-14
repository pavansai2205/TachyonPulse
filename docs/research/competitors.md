# Competitor Comparison

| Tool                               | How it attaches                  | Async / Event-loop support                               | Key limits                                                         | Notes                                                     |
| ---------------------------------- | -------------------------------- | -------------------------------------------------------- | ------------------------------------------------------------------ | --------------------------------------------------------- |
| **Tachyon** (`profiling.sampling`) | Attach by PID or run a script    | Basic stack sampling; no special coroutine awareness yet | Brand new (3.15); Windows support less mature                      | Standard library, very low overhead, high sampling rates  |
| **py-spy**                         | Attach by PID (ptrace)           | Limited; shows stacks but no deep async context          | Needs root/elevated on many systems; no built-in blocker detection | Mature, excellent flame graphs, very popular              |
| **Austin**                         | Attach by PID or launch          | Stack sampling; native frames optional                   | Output is binary (MOJO); needs extra tools for visualization       | Very low overhead, good multi-process support             |
| **Pyroscope**                      | Continuous (SDK or agent)        | Depends on integration                                   | Requires server + agent; heavier setup                             | Continuous profiling platform, great for long-term trends |
| **Scalene**                        | Must launch the program under it | Good line-level + some await awareness                   | Cannot attach to already-running process                           | Excellent CPU/memory/GPU detail, AI suggestions           |

**Summary of gaps TachyonPulse tries to address**

- True low-overhead attach using the new standard-library profiler
- Explicit detection of event-loop blockers (>20 ms)
- Live updating dashboard + differential comparison
- One-shot dump of hung processes
