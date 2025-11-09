import time
import psutil
from prometheus_client import start_http_server, Gauge

print("Exporter script started...")

# --- Create Prometheus Metrics ---
# Gauges represent a value that can go up or down.
CPU_USAGE = Gauge('system_cpu_usage_percent', 'Current CPU usage percentage')
MEMORY_USAGE = Gauge('system_memory_usage_percent', 'Current memory usage percentage')

# We use Gauges for totals as well. Prometheus's rate() function 
# can calculate the per-second change on these.
DISK_READ_TOTAL = Gauge('system_disk_read_bytes_total', 'Total bytes read from disk since boot')
DISK_WRITE_TOTAL = Gauge('system_disk_write_bytes_total', 'Total bytes written to disk since boot')
NET_SENT_TOTAL = Gauge('system_net_sent_bytes_total', 'Total bytes sent over the network since boot')
NET_RECV_TOTAL = Gauge('system_net_recv_bytes_total', 'Total bytes received over the network since boot')

def update_metrics():
    """
    Fetches current system metrics from psutil 
    and updates the Prometheus Gauges.
    """
    try:
        # --- Get CPU and Memory ---
        cpu_percent = psutil.cpu_percent()
        mem_percent = psutil.virtual_memory().percent
        
        # --- Get Disk I/O ---
        # disk_io_counters() gives system-wide totals
        disk_io = psutil.disk_io_counters()
        
        # --- Get Network I/O ---
        # net_io_counters() gives system-wide totals
        net_io = psutil.net_io_counters()

        # --- Set the Gauge Values ---
        CPU_USAGE.set(cpu_percent)
        MEMORY_USAGE.set(mem_percent)
        
        DISK_READ_TOTAL.set(disk_io.read_bytes)
        DISK_WRITE_TOTAL.set(disk_io.write_bytes)
        
        NET_SENT_TOTAL.set(net_io.bytes_sent)
        NET_RECV_TOTAL.set(net_io.bytes_recv)
        
        
    
    except Exception as e:
        print(f"Error updating metrics: {e}")

if __name__ == '__main__':
    # Start an HTTP server to expose the metrics on port 9001
    start_http_server(9001)
    print("Prometheus exporter is running on http://localhost:9001")
    
    # Main loop to update metrics periodically
    while True:
        update_metrics()
        # Update metrics every 5 seconds
        time.sleep(5)