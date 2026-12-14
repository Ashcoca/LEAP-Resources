# PGBENCH

[pgbench](https://pgbench.com/) comes preinstalled with Postgres

To verify installation:

```bash
pgbench --version
```

If the above returns `command not found` then go ahead and install pgbench:

```bash
sudo dnf install postgresql-contrib
```

## Setup Queries

### write_test.sql (Simulates normal writes):

```sql
\set id random(1, 100000)
BEGIN;
UPDATE accounts SET balance = balance + 10 WHERE aid = :id;
INSERT INTO history (tid, bid, aid, delta, mtime) VALUES (1, 1, :id, 10, CURRENT_TIMESTAMP);
COMMIT;
```

### `report_read.sql` (Simulates a heavy analytical/reporting query)
```sql
SELECT bid, COUNT(*), SUM(balance), AVG(balance)
FROM accounts
GROUP BY bid
ORDER BY SUM(balance) DESC;
```

## Run the Baseline (Writes Only)

Run only the write script for 60 seconds using 20 concurrent clients (`-c 20`) across 4 worker threads (`-j 4`):

```bash
pgbench -h localhost -U postgres -d <your_db_name> \
  -c 20 -j 4 -T 60 \
  -f write_test.sql
```

Record the **TPS (transactions per second)** and **latency average** from the output.



## Run the Writes + Heavy Reads

Pass both `-f` flags into `pgbench` with `@weight` suffixes to control the traffic ratio. 

For example, `@4` and `@1` creates an **80% write / 20% heavy-report mix** running concurrently:

```bash
pgbench -h localhost -U postgres -d your_db_name \
  -c 20 -j 4 -T 60 \
  -f write_test.sql@4 \
  -f report_read.sql@1
```


## Interpret the Results

`pgbench` outputs latency at the bottom of the test summary. 

Compare the `write_test.sql` numbers between **Step 2** and **Step 3**:

| Metric Behavior | Diagnosis | Recommended Action |
| :--- | :--- | :--- |
| **Write latency rises slightly**, TPS stays relatively steady | Normal resource sharing (CPU/disk I/O) | Safe to keep reporting on the primary node for now. |
| **Write latency spikes sharply** or **TPS drops significantly** | Disk I/O saturation, `work_mem` disk spills, or lock contention | Offload reporting queries to a **read replica** or tune `work_mem` / indexes. |
