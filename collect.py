#!/usr/bin/env python3
"""One read-only sampler, one sample/second. No external packages or shell calls."""
import json
import time
from pathlib import Path


def read(path):
    try:
        return Path(path).read_text()
    except OSError:
        return ''


def snapshot():
    cpu = next((line for line in read('/proc/stat').splitlines() if line.startswith('cpu ')), '')
    ticks = list(map(int, cpu.split()[1:9]))
    total = sum(ticks)
    idle = sum(ticks[3:5])
    mem = {}
    for line in read('/proc/meminfo').splitlines():
        key, value = line.split(':', 1)
        mem[key] = int(value.split()[0]) * 1024
    memory_total = mem.get('MemTotal', 0)
    available = mem.get('MemAvailable', mem.get('MemFree', 0))
    devices = {}
    for line in read('/proc/net/dev').splitlines():
        if ':' in line:
            name, counters = line.split(':', 1)
            fields = counters.split()
            if name.strip() != 'lo' and len(fields) >= 16:
                devices[name.strip()] = (int(fields[0]), int(fields[8]))
    # Count one default-route interface; do not double-count bridges/VPNs.
    routes = []
    for line in read('/proc/net/route').splitlines()[1:]:
        fields = line.split()
        if len(fields) > 7 and fields[1] == '00000000' and int(fields[3], 16) & 1:
            routes.append((int(fields[6]), fields[0]))
    if not routes:
        for line in read('/proc/net/ipv6_route').splitlines():
            fields = line.split()
            if len(fields) >= 10 and fields[0] == '0' * 32 and fields[1] == '00' and int(fields[8], 16) & 1:
                routes.append((int(fields[5], 16), fields[-1]))
    interface = next((name for _, name in sorted(routes) if name in devices), '')
    if not interface:
        interface = next((name for name in sorted(devices)
                          if read('/sys/class/net/' + name + '/operstate').strip() == 'up'), '')
    signal = None
    for line in read('/proc/net/wireless').splitlines()[2:]:
        if ':' in line:
            name, data = line.split(':', 1)
            fields = data.split()
            if name.strip() == interface and len(fields) >= 2:
                signal = max(0, min(100, round(float(fields[1].rstrip('.')) / 70 * 100)))
    return {'time': time.monotonic(), 'total': total, 'idle': idle,
            'memoryTotal': memory_total, 'memoryUsed': max(0, memory_total - available),
            'interface': interface, 'rx': devices.get(interface, (0, 0))[0],
            'tx': devices.get(interface, (0, 0))[1], 'signal': signal}


def calculate(current, previous):
    elapsed = max(0.001, current['time'] - previous['time'])
    delta = current['total'] - previous['total']
    cpu = max(0, min(100, 100 * (1 - (current['idle'] - previous['idle']) / delta))) if delta > 0 else 0
    same = current['interface'] == previous['interface']
    return {'cpu': round(cpu, 1),
            'ram': round(current['memoryUsed'] / max(1, current['memoryTotal']) * 100, 1),
            'memoryUsed': current['memoryUsed'], 'memoryTotal': current['memoryTotal'],
            'rx': max(0, current['rx'] - previous['rx']) / elapsed if same else 0,
            'tx': max(0, current['tx'] - previous['tx']) / elapsed if same else 0,
            'interface': current['interface'], 'signal': current['signal']}


def main():
    previous = snapshot()
    while True:
        time.sleep(1)
        current = snapshot()
        try:
            print(json.dumps(calculate(current, previous)), flush=True)
        except BrokenPipeError:
            return
        previous = current


if __name__ == '__main__':
    main()
