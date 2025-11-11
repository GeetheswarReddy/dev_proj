# DevOps Monitoring Project
Hange to add to the ihfsjbafallahsjfhbjasfvva-AKHIL
This project implements a complete, containerized monitoring stack using **Prometheus**, **Grafana**, and a custom Python **`psutil` exporter**.

The entire stack is orchestrated with **Docker Compose** and includes a **GitHub Actions CI/CD pipeline** for automated builds.

## 🚀 How to Run

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/devops-monitoring-project.git](https://github.com/YOUR_USERNAME/devops-monitoring-project.git)
    cd devops-monitoring-project
    ```

2.  **Start the entire stack:**
    ```bash
    docker compose up -d
    ```

3.  **Access the services:**
    * **Prometheus:** `http://localhost:9090`
    * **Grafana:** `http://localhost:3000` (Login: `admin` / `admin`)
    * **Exporter Metrics:** `http://localhost:9001`

## 📊 Grafana Dashboard Plan

Once Grafana is running, you will manually create a dashboard with the following panels:

1.  **Configure the Data Source:**
    * Go to Configuration (gear icon) > Data Sources > Add data source.
    * Select **Prometheus**.
    * Set the **Prometheus server URL** to: `http://prometheus:9090`
    * Click "Save & Test".

2.  **Create a New Dashboard:**
    * Go to Dashboards (grid icon) > New > New Dashboard.

3.  **Panel 1: CPU Usage (Gauge)**
    * **PromQL Query:** `system_cpu_usage_percent`
    * **Visualization:** Gauge

4.  **Panel 2: Memory Usage (Gauge)**
    * **PromQL Query:** `system_memory_usage_percent`
    * **Visualization:** Gauge

5.  **Panel 3: Disk I/O Rate (Time-series Graph)**
    * **PromQL Query A (Read):** `rate(system_disk_read_bytes_total[1m])`
    * **PromQL Query B (Write):** `rate(system_disk_write_bytes_total[1m])`
    * **Unit:** Data > Bytes/sec

6.  **Panel 4: Network Traffic (Time-series Graph)**
    * **PromQL Query A (Sent):** `rate(system_net_sent_bytes_total[1m])`
    * **PromQL Query B (Received):** `rate(system_net_recv_bytes_total[1m])`
    * **Unit:** Data > Bytes/sec