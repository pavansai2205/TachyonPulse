# Problem Statement

Modern Python services (especially those built with asyncio / FastAPI) often suffer from hard-to-diagnose performance problems: a single blocking call can freeze the entire event loop, causing latency spikes or complete hangs. Traditional deterministic profilers (cProfile / profiling.tracing) introduce significant overhead and usually require restarting the process, making them unsuitable for production or long-running services.

Existing sampling tools (py-spy, Austin, Scalene, Pyroscope) solve parts of the problem but each has gaps: limited async awareness, no built-in blocker detection, no live dashboard, or require external infrastructure.

**TachyonPulse** aims to fill this gap by building a practical tool on top of Python 3.15’s new standard-library sampling profiler (Tachyon / `profiling.sampling`). It will:

- Attach to a running process by PID with very low overhead
- Capture both wall-clock and CPU samples
- Detect long event-loop blockers
- Provide a live web dashboard with flame graphs and differential views
- Support one-shot dumps of hung processes

The target users are developers and operators of async Python services who need fast, low-friction diagnosis without restarting production processes.
