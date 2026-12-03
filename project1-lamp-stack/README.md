# Project 1 - Secure LAMP Stack on AWS EC2

A Linux server on AWS EC2 hosting two static websites and a PHP CRUD app
backed by MySQL, behind an Apache reverse proxy, with layered security.

## Architecture

```
Internet
   |  [Layer 1] AWS Security Group: only my IP, ports 22 + 80
   |  [Layer 2] UFW firewall: only 22 + 80, default deny incoming
   v
Apache :80 -- site1.test / site2.test / site3.test   (static HTML)
           -- app.test  (reverse proxy, no DocumentRoot)
                  |
                  v
           Apache 127.0.0.1:8080  (PHP backend, internal only)
                  |  reads /var/www/app_config/config.php (640, ubuntu:www-data)
                  v
           MySQL 127.0.0.1:3306   (user kemo: CRUD only on app_db)
```

## Tech Stack

| Component | Tool |
|---|---|
| Cloud | AWS EC2 (Ubuntu 26.04 LTS, t3.micro, eu-north-1) |
| Web server | Apache 2.4 (Name-based Virtual Hosts + mod_proxy) |
| App | PHP 8.5 with PDO |
| Database | MySQL 8.4 |
| Firewall | AWS Security Group + UFW |

## Security

| Threat | Protection |
|---|---|
| Public access to DB / backend | Security Group + UFW + bind to 127.0.0.1 |
| DB password leak | Config file outside DocumentRoot, mode 640, not in Git |
| Over-privileged DB user | `kemo` has only SELECT/INSERT/UPDATE/DELETE on `app_db` |
| SQL Injection | Prepared statements (`prepare` + `execute` with `?`) |
| XSS | `htmlspecialchars()` on all output |
| Invalid input | Server-side validation + `(int)` cast for IDs |
| Low memory (1 GB RAM) | 1 GB swap file, persisted in `/etc/fstab` |

## Repository Structure

```
project1-lamp-stack/
├── apache/        # Virtual host configs + ports.conf
├── web/           # site1, site2, site3 (HTML) + app (PHP)
├── db/            # schema.sql + users.example.sql
└── app_config/    # config.example.php (no real secrets)
```

## How to Recreate

1. Launch an Ubuntu EC2 instance. Security Group: allow 22 and 80 from your IP only.

2. Install packages:
   ```bash
   sudo apt update
   sudo apt install -y apache2 mysql-server php libapache2-mod-php php-mysql
   ```

3. Add swap:
   ```bash
   sudo fallocate -l 1G /swapfile
   sudo chmod 600 /swapfile
   sudo mkswap /swapfile
   sudo swapon /swapfile
   echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
   ```

4. Database (edit the password in `users.example.sql` first):
   ```bash
   sudo mysql < db/users.example.sql
   sudo mysql app_db < db/schema.sql
   ```

5. Secure config:
   ```bash
   sudo mkdir /var/www/app_config
   sudo cp app_config/config.example.php /var/www/app_config/config.php
   sudo nano /var/www/app_config/config.php      # set the real password
   sudo chown -R ubuntu:www-data /var/www/app_config
   sudo chmod 750 /var/www/app_config
   sudo chmod 640 /var/www/app_config/config.php
   ```

6. Web files and Apache:
   ```bash
   sudo cp -r web/* /var/www/
   sudo cp apache/*.conf /etc/apache2/sites-available/
   sudo mv /etc/apache2/sites-available/ports.conf /etc/apache2/ports.conf
   sudo a2enmod proxy proxy_http
   sudo a2ensite site1 site2 site3 app app-proxy
   sudo apache2ctl configtest
   sudo systemctl restart apache2
   ```

7. Firewall:
   ```bash
   sudo ufw allow OpenSSH
   sudo ufw allow 80/tcp
   sudo ufw enable
   ```

8. On your local machine, add to `/etc/hosts`:
   ```
   <EC2_PUBLIC_IP>  site1.test site2.test site3.test app.test
   ```

## Verification

```bash
curl -H "Host: site1.test" http://localhost     # Welcome to Site 1
sudo ss -tlnp                                   # 3306 and 8080 on 127.0.0.1 only
sudo ufw status verbose                         # default deny incoming
nc -zv -w 5 <EC2_PUBLIC_IP> 3306                # from outside: timed out
sudo mysql -e "SHOW GRANTS FOR 'kemo'@'localhost';"
```

## Lessons Learned

- **Defense in depth:** I protected the database and the backend with three
  independent layers (AWS Security Group, UFW, and binding to 127.0.0.1).
  I verified it from outside with `nc`: port 3306 timed out, and even inside
  the server, the backend refused connections on the private IP.

- **Keeping secrets out of the web root:** The PHP app talks to MySQL with a
  password stored outside the DocumentRoot, readable only by `www-data` (640).
  If PHP ever breaks, Apache cannot serve this file, and it is never pushed to Git.

- **Never trust user input:** I blocked SQL Injection with prepared statements
  and XSS with `htmlspecialchars()`, then attacked my own app to prove it:
  both payloads were stored and shown as plain text.

- **Least privilege, learned the hard way:** At first I gave the app user
  `ALL PRIVILEGES` by mistake, and it was able to `DROP` the employees table.
  I fixed it with `REVOKE`, kept only CRUD on `app_db`, and verified that
  `DROP` and `CREATE` are now denied.
