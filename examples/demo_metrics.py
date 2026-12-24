from runtime_instrumentation.profiler import Profiler

profiler = Profiler()

profiler.start()

with profiler.track("task1"):
    sum(range(100000))

with profiler.track("task2"):
    sum(range(500000))

with profiler.track("task3"):
    sum(range(1000000))

report = profiler.get_performance_metrics()

print("\n========== TACHYONPULSE PERFORMANCE REPORT ==========")

for metric, value in report.items():
    print(f"{metric}: {value}")

print("=====================================================")