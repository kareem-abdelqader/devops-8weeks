# Project 2: MySQL Source/Replica Replication + Backups

## Architecture

```text
                         Internet
                            |
                       [ Admin PC ]
                            |
            SSH (22) + HTTP (80) from My IP only
                            |
     +----------------------+------------------------+
     |              AWS Default VPC                  |
     |              Subnet 172.31.32.0/20            |
     |                                               |
     |   +-------------------------------------+     |
     |   | app-source (172.31.47.119)          |     |
     |   |  - Apache + PHP (app)               |     |
     |   |  - MySQL SOURCE                     |     |
     |   |    server_id    = 1                 |     |
     |   |    bind-address = 127.0.0.1,        |     |
     |   |                   172.31.47.119     |     |
     |   +-------------------------------------+     |
     |        ^                      |               |
     |        | 3306                 | 3306          |
     |        | Replication          | App reads     |
     |        | (replica pulls       | (PHP SELECT)  |
     |        |  binlog)             v               |
     |   +-------------------------------------+     |
     |   | mysql-replica (172.31.35.105)       |     |
     |   |  - MySQL REPLICA only               |     |
     |   |    server_id    = 2                 |     |
     |   |    bind-address = 172.31.35.105     |     |
     |   +-------------------------------------+     |
     +-----------------------------------------------+
```

## Servers

| Server        | Role                        | Private IP    |
|---------------|-----------------------------|---------------|
| app-source    | Apache + PHP + MySQL Source | 172.31.47.119 |
| mysql-replica | MySQL Replica               | 172.31.35.105 |

## Required Ports

| From          | To            | Port | Purpose                   |
|---------------|---------------|------|---------------------------|
| My IP         | app-source    | 22   | SSH                       |
| My IP         | app-source    | 80   | HTTP                      |
| My IP         | mysql-replica | 22   | SSH                       |
| mysql-replica | app-source    | 3306 | Replication (pull binlog) |
| app-source    | mysql-replica | 3306 | App reads (PHP SELECT)    |

## Test Plan

| # | Test Case | How to Test | Expected Result |
|---|-----------|-------------|-----------------|
| 1 | Replication Health | Check replica status (`SHOW REPLICA STATUS\G`) | `IO = Yes`, `SQL = Yes`, no errors, lag ≈ 0 |
| 2 | Data Replication | `INSERT` on Source, `SELECT` on Replica | Row appears within seconds |
| 3 | Read/Write Split | Stop replication, then add a new employee from the web page | Employee saved in Source, **not visible** on the page until replication starts again |
| 4 | Security | Run `nc` from local machine to port `3306` on both servers | Connection `Timeout` on both servers |
| 5 | Backup + Restore | Take a backup, delete a test row, then restore | Deleted row is restored |