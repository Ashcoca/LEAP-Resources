# AWS Content

## Provision Accounts

1. Sign in using Instructor provided credentials

[https://ashcoca.signin.aws.amazon.com/console](https://ashcoca.signin.aws.amazon.com/console)

**Username:** student

**Password:** On whiteboard

2. We'll intro IAM and how to create users with policies and how to add users to groups. We have created a group - `students` - use that one for now.

3. Create an IAM user for yourself and add the new user (you) to the `students` group.

4. After creating your new user account, click "View User" in the banner. If the banner doesn't appear, go to the list of users and find your newly created user account and click on it to be taken to the user page.

5. Select the **Security Credentials** tab and in the **Console Sign In** block, select **Enable Console Access**

6. Create a new password for yourself that you'll remember!

7. Sign out as student.

8. Use the sign in URL [https://ashcoca.signin.aws.amazon.com/console](https://ashcoca.signin.aws.amazon.com/console) and sign in with your new user account.

## Setup CLI

Step 1: Download and configure AWS CLI

## Naming Conventions

A strong naming convention follows a predictable, delimited pattern. Some AWS services restrict uppercase letters and underscores (such as S3 buckets), sop plan to standardize on **lowercase alphanumeric characters and hyphens**.

### Standard Pattern

`[project]-[environment]-[region]-[resource-type]-[identifier]`

For the sake of this project and to simplify things, we'll use the following convention:

`[your-name]-[team-name]-[resource-type]-[identifier]`

- **Examples:**
  - `app-prod-use1-vpc-main`
  - `app-dev-usw2-ec2-backend-01`
  - `app-staging-use1-s3-static-assets`

### Naming Best Practices

- **Keep it short:** Many AWS resources have strict character limits (IAM roles cap at 64 characters, load balancers at 32, and S3 buckets at 63 for some reason (if anyone knows why speak up and let me know to be rewarded with a pokemon card).
- **Use standard abbreviations:** Shorten regions (`use1` for `us-east-1`) and resource types (`sg` for security group, `alb` for application load balancer) to save space.
- **Avoid mutable data:** Never include IP addresses, team member names, or temporary statuses in resource names, as changing them requires recreating the resource.

---

### Core Tagging Schema

Tags are case-sensitive key-value pairs attached to AWS resources. Standardize on **lowercase keys and values** to prevent duplicate reporting in AWS Cost Explorer.

| Category       | Tag Key       | Example Values                          | Purpose                                                                  |
| :------------- | :------------ | :-------------------------------------- | :----------------------------------------------------------------------- |
| **Technical**  | `environment` | `prod`, `staging`, `dev`, `sandbox`     | Separates workloads for automation and access policies.                  |
| **Technical**  | `application` | `matrix-backend`, `auth-service`        | Groups resources belonging to a specific service or product.             |
| **Ownership**  | `owner`       | `platform-team`, `jane-doe`             | Identifies who maintains the resource and receives alerts.               |
| **Financial**  | `cost-center` | `cc-4021`, `engineering`                | Tracks spend by department or budget code for chargebacks.               |
| **Automation** | `managed-by`  | `terraform`, `cloudformation`, `manual` | Prevents accidental manual edits to Infrastructure-as-Code (IaC) assets. |

---

You can read more about Tagging conventions here: [https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html)

## Provision EC2

**Provision:** AWS EC2 instance - we'll go through this together so follow along, but the following bullet points are provided for reference.

**Provision:** Ubuntu instance

**Provision:** M6.large or similar (2 vCPUs, 8 GiB RAM)

**Provision:** 100 GB block storage (we may not need all this space, but it is cheap and we don't want to have to bother recreating an instance in the future)

### Concepts

- **Amazon EC2 (Elastic Compute Cloud):** Virtual servers in the cloud that let you rent computing power on demand instead of buying and maintaining physical hardware.
- **AMI (Amazon Machine Image):** The pre-configured software template used to launch an instance. Choosing **Ubuntu** gives us a standard, widely supported Linux operating system with familiar package management (`apt`).
- **Instance Type (`m6i.large`):** Defines the virtual hardware specs (CPU, memory, and networking) allocated to the server:
  - **`m`** = General Purpose family (balanced compute, memory, and networking).
  - **`6i`** = 6th generation hardware powered by Intel processors (newer generations generally offer better price-to-performance than older ones like `m5`).
  - **`.large`** = The size tier—in this case, **2 vCPUs and 8 GiB of RAM**, which gives enough headroom for running Docker containers, build tools, or backend services smoothly.
- **Amazon EBS (Elastic Block Store):** Persistent virtual hard drive storage attached to your EC2 instance. Unlike temporary instance store volumes, EBS data survives instance stops and reboots. Provisioning **100 GB (gp3)** up front avoids running out of disk space from Docker images, logs, or dependencies later—and while EBS volumes can be expanded dynamically, sizing appropriately at launch saves troubleshooting time.
- **Naming & Tagging:** Remember to apply our standard naming convention (`app-prod-use1-ec2-web-01`) and core tags (`environment`, `application`, `owner`, `cost-center`, `managed-by`) in the **Name and tags** section during launch.

## Creating new IAM Role

**IAM Instance Profile:** Create an IAM Role for EC2 named `app-prod-use1-iam-role-secrets-reader` (since we're using the AWS Console, this automatically creates a matching Instance Profile with the same name—this will come in handy later when we dynamically provision resources).

Attach the following inline permissions policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowAppProductionSecretsRead",
      "Effect": "Allow",
      "Action": "secretsmanager:GetSecretValue",
      "Resource": "arn:aws:secretsmanager:*:*:secret:app/production/*"
    }
  ]
}
```

> Note on "Version": "2012-10-17": Do not change this date to today's date. This value specifies the version of the AWS IAM policy language syntax (last updated on October 17, 2012), not when the policy was written. Changing it will cause AWS to reject the policy as malformed.

## Attaching Role to Instance

Go to Instances => Actions => Security => Modify IAM Role

## Connecting to EC2

Go to Instances => Connect

You have the option to use CloudShell here, but we're going to setup your ssh through the terminal, just like we did for our Linux VMs (but these will be way faster).

1. Find where you saved your keys from earlier
2. Run this command `chmod 400 "<your-key>.pem"`

> `chmod 400` sets a file's permissions so that only the file's owner can read it, while completely blocking everyone else from reading, editing, or executing it.

3. Connect using: `ssh -i "<your-key>.pem" ubuntu@ec2-54-234-100-73.compute-1.amazonaws.com`

## Configuring EC2 With Tools

Run this script in the advanced section.

The purpose of this is to install the necessary tools that we're using in our application, specifically docker, but we're installing maven and java 21 as well in the event that testing/debugging is necessary.

```bash
#!/bin/bash
apt-get update
apt-get install -y ca-certificates curl maven openjdk-21-jdk
install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
usermod -aG docker ubuntu
```

If you additionally need `node.js` or other tooling, talk to the instructors and they can help walk you through the installation process.

#### Creating an AMI (Amazon Machine Image)

**Creating an AMI is provided for information purposes ONLY**

After you install these tools on an Amazon EC2 instance, you can (but shouldn't) create an Amazon Machine Image (AMI) from that instance. Creating an AMI makes it easy to provision multiple Amazon EC2 instances with the same tooling.

## Exposing the Frontend

\***\*If\*\*** your application runs on port 4200, it will not be accessible through your AWS public IP by default. To fix this temporarily, add an inbound rule to your EC2 security group allowing traffic on port 4200.

A better long-term solution is to map your frontend to port 80 (the default HTTP port) - for example, using Docker port mapping (80:4200). Mapping 80:4200 exposes port 80 on your EC2 instance, meaning external traffic hitting `http://<your-fancy-public-ip>` (which defaults to port 80) will be routed to port 4200 inside your Docker container.

An even better production solution is to put a reverse proxy like Nginx in front of your app. Like Docker port mapping (80:4200), it lets users visit your public IP on port 80 without typing :4200 - while also handling HTTPS (SSL), serving static assets faster, and routing /api requests to your backend on the same domain.

```
  frontend:
    build: ./book-manager-ui
    depends_on:
      - backend
    ports:
      - "80:4200" # or 80:80
```

### Configuring Endpoints and CORS

You \***\*MAY\*\*** run into CORS issues and other problems connecting to your backend if you have `localhost` hardcoded in your application.

Instead of writing:

```
private baseUrl = 'http://localhost:8080/api/books';
```

Try this:

```
private baseUrl = '/api/books';

```

> [!WARNING]
> Check your CORS policy in your application

```

  public void addCorsMappings(CorsRegistry registry) {
      registry
          .addMapping("/api/**")
          .allowedOrigins("http://localhost:4200")
          .allowedMethods("GET", "POST", "PATCH", "DELETE");
  }
```

You may need to update the `.allowedOrigins`. For now we can set it to `("*")` but we'll need to tighten up security later on to prevent malicious cross site requests in the future (we can fix this by updating the `allowedOrigins` to only allow your elastic IP or domain once that is set up).

## Migrating to S3 (Tuesday)

### Step 1: Build the Private Storage (S3)

1. Create a Private S3 Bucket:

   • Create a single S3 bucket for your Client UI (`<name>-<team>-<`).

   • Keep "Block all public access" CHECKED (Enabled). Because CloudFront will authenticate using Origin Access Control (OAC), your bucket remains completely locked down from the public internet.

   • **DO NOT** enable Static Website Hosting on the bucket.

### Step 2: Configure & Build the Angular App

1.  Update Environment Variables for Relative API Routing:

    • Because CloudFront serves your site over https://, calling raw http:// EC2 IP addresses directly from Angular triggers browser Mixed Content blocks. Instead, route API traffic through CloudFront using relative paths:

        • AUTH_API_URL: `/api/auth`
        • ORDERS_API_URL: `/api/orders`

2.  Compile and Upload the Client UI:

    • Run `ng build` in your Angular project.

    • Upload the contents inside `dist/<project-name>/browser/` directly to the root of your S3 bucket (`s3://my-app-client-ui/`).

### Step 3: Create the CloudFront Distribution & Origins

1. Create a CloudFront Distribution (Client UI Origin):

   • Open the CloudFront Console and click Create distribution.

   • Origin type: Select Amazon S3.

   • Origin (S3 origin): Click Browse S3 (or use the dropdown) and select your bucket (`<bucket-name>.s3.<region>.amazonaws.com`). Leave Origin path blank.

   • Settings (OAC): Ensure Allow private S3 bucket access to CloudFront - Recommended is checked. This automatically creates an Origin Access Control (OAC) profile and updates your S3 bucket policy upon creation.

   • Cache & Security Settings: Keep `Use recommended cache` settings tailored to serving S3 content selected, and set Viewer protocol policy to Redirect HTTP to HTTPS.

   • Complete the wizard and click Create distribution.

2. Set the Default Root Object:

   • Once created, stay on the General tab and click Edit in the top-right corner of the Settings box.

   • Scroll down to Default root object - optional, type index.html, and click Save changes.

3. Add Origins 2 - (EC2 Microservices):
   • (Note: CloudFront requires a domain name rather than a raw IP address for custom origins. Use your EC2 Public DNS name, e.g., `ec2....https://amazonaws.com`)

   • Go to the Origins tab and click Create origin.

   • Backend Service Origin: Paste your EC2 Public DNS name, set Protocol to HTTP only, set HTTP port to 8080 (or whatever port your backend runs on), and name it AshIsAwesome-Service-EC2....just kidding, name it Backend-Service-EC2.

   • Optional Security Tip: In your EC2 Security Group, you can restrict ports 4200 and 8080 to the com.amazonaws.global.cloudfront.origin-facing managed prefix list so users cannot bypass CloudFront

#### Step 3.5: Allow Inbound Traffic to EC2

You'll also need to configure your inbound ports for your EC2 instance to accept traffic from your new s3 hosted frontend.

• Go to the EC2 AWS console, and select your Instance.

• Then select the `Security` tab and select the active security group.

• You'll need to select `edit inbound rules` and add a rule.

Create a rule with the following settings:

• Type: Custom TCP

• Port Range: 4200

• Source Type: Custom

• Source: 0.0.0.0/0

Then give it a name, something descriptive like "Backend_Access" (teehee)

### Step 4: Configure Routing Behaviors

Go to the Behaviors tab in your CloudFront distribution and create the following behaviors (keep Viewer protocol policy set to Redirect HTTP to HTTPS on all of them):

1. API Behavior:

   • Path pattern: `/api/*` (match it to your backend API format, if you don't use the `/api/*` and just have routes like `/orders/*` then use that format.

   • Origin: Backend-Service-EC2 (Port 8080)

   • Allowed HTTP methods: GET, HEAD, OPTIONS, PUT, POST, PATCH, DELETE

   • Cache policy: CachingDisabled

   • Origin request policy: AllViewer

## Debugging

### Fix Angular Deep-Link Refresh Routing

Because S3 doesn't know about Angular's client-side routing, refreshing a sub-route like `/dashboard` will throw a 403 Access Denied error unless CloudFront falls back to index.html. With a single Angular app, you can configure this directly in Custom error responses:

1. In your CloudFront distribution, go to the Error pages tab and click Create custom error response.
2. Set HTTP error code to 403: Forbidden.
3. Select Yes for Customize error response.
4. Set Response page path to `/index.html` and HTTP response code to `200: OK`.
5. Click Create custom error response.

### CloudFront S3 Bucket Policy (Fixes 403 Forbidden UI Errors)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowCloudFrontProxyRead",
      "Effect": "Allow",
      "Principal": {
        "Service": "cloudfront.amazonaws.com"
      },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::YOUR-S3-BUCKET-NAME/*",
      "Condition": {
        "StringEquals": {
          "AWS:SourceArn": "arn:aws:cloudfront::YOUR-AWS-ACCOUNT-ID:distribution/YOUR-CLOUDFRONT-DISTRIBUTION-ID"
        }
      }
    }
  ]
}
```

> Both of the above are 403 errors. Here's a tip for debugging.
>
> 1. Infrastructure / Edge Layer (often says "Access Denied"). Usually points to an AWS S3 bucket policy, CloudFront Origin Access Control (OAC) misconfiguration, or a Web Application Firewall (WAF) blocking the request before it ever reaches your code.
> 2. Application / Server Layer (often says "Forbidden"). Usually points to your backend security configuration (e.g., Spring Security rejecting a role/JWT, missing CORS headers on a preflight/POST request, or Nginx file permissions).

'

## Verification Checklist

• Client UI: Visit `https://<your-cloudfront-domain>.cloudfront.net/` and refresh on a sub-route (like /dashboard) to verify it loads without a 403 error.

• Backend APIs: Open browser DevTools -> Network tab and confirm `/api/*` and `/api/orders/` calls return 200 OK over `https://` with zero CORS or Mixed Content errors.

> [!Note]
> When you stop/start your EC2 instance, your public IPv4 address will change, also changing your DNS address. So everytime your EC2 instance goes through a stop/start process you need to update your Cloudfront OAC to point to the new IPv4 DNS address. <br>
> Consider using an Elastic IP to not have to manaully configure the Cloundfront OAC everytime you stop/start the EC2 instance.

## Migrating to RDS

Data on an EC2 disk is destroyed whenever we terminate an instance. For the book manager app, this means we lose the books we read and want to read! NOOOOO!

Just like when we split out Angular, this step only touches the backend. The frontend and its CloudFront URL will never notice the database changed. RDS is a managed PostgreSQL running in the VPC's **private subnets** — reachable only from inside the VPC, backed up, and independent of the instance's life.

Our data will now survive an accidental termination of our instance (sorry again gang).

> **Naming convention:** `[name]-[team]-[resource]-[identifier]`. Keep everything lowercase with hyphens.

### Creating a DB Subnet Group

RDS needs at least two subnets in different Availability Zones so a future standby database has somewhere to live.

- Open **RDS → Subnet groups → Create DB subnet group**
- **Name:** `<name>-<team>-dbsubnet-postgres`
- **Description:** `Private subnets for [name] [project] RDS`
- **VPC:** Select your VPC
- **Availability Zones:** Select the two AZs holding your private subnets (e.g., `us-east-1a` and `us-east-1b`)
- **Subnets:** Select both private subnets (`10.0.10.0/24` and `10.0.11.0/24`), then click **Create**

### Creating the Database Security Group

Instead of hardcoding an IP address, we let the database trust anything wearing the backend's security group.

- Open **EC2 → Security Groups → Create security group**
- **Name:** `<name>-<team>-sg-db`
- **Description:** `Allow PostgreSQL access from backend security group`
- **VPC:** Select the same VPC
- **Inbound rules → Add rule:**
  - **Type:** `PostgreSQL` (Port `5432`)
  - **Source:** Custom → select `<name>-<team>-sg-backend` from the dropdown
- Click **Create security group**

### Launching the RDS Instance

- Open **RDS → Databases → Create database**
- **Engine options:** `PostgreSQL`
- **Templates:** `Free tier` (or `Dev/Test`)
- **DB instance identifier:** `<name>-<team>-rds-postgres`
- **Master username:** `bookadmin`
- **Credentials management:** Select **Self managed** and enter a strong master password
- **Instance configuration:** `db.t3.micro` (or `db.t4g.micro`)
- **Storage:** `20 GiB` (`gp3`)
- **Connectivity:**
  - **Compute resource:** Select **Don’t connect to an EC2 compute resource**
  - **VPC:** Select your VPC
  - **DB subnet group:** `<name>-<team>-dbsubnet-postgres`
  - **Public access:** **No** (keeps the database off the public internet)
  - **VPC security group:** Choose existing → select `<name>-<team>-sg-db` (remove `default`)
- **Additional configuration → Initial database name:** `bookmanager` (for this demo)
- Click **Create database** and wait ~5–10 minutes until status is **Available**, then copy the **Endpoint** address

### Verify Connection

```bash
docker run --rm postgres:17 pg_isready \
  -h app-prod-use1-rds-bookmanager.xxxxxxxxxx.us-east-1.rds.amazonaws.com -p 5432
```

Then **delete the `db` service, the backend's `depends_on` block, and the `pgdata` volume declaration** from `docker-compose.ec2.yml`, and:

```
docker compose -f docker-compose.yml up -d --remove-orphans
docker compose -f docker-compose.yml logs -f backend
# expected: HikariPool-1 - Start completed.
```

Then create our Database inside our new RDS instance:

```
docker run --rm -e PGPASSWORD='<rds-master-password>' postgres:17 \
  psql -h database-1.cmfosi4ig8ve.us-east-1.rds.amazonaws.com -U bookadmin -d postgres \
  -c "CREATE DATABASE bookmanager;"
# Expected output: CREATE DATABASE
```

### Migrating Existing Data (Optional)

If you already added books to your local EC2 database and want to keep them, pipe a dump directly into RDS from your EC2 instance:

- SSH into your EC2 instance and run:

```bash
# dump from the running postgres container (custom format, -Fc)
cd ~/book-manager
docker compose -f docker-compose.ec2.yml exec -T db \
  pg_dump -U bookuser -d bookmanager -Fc > bookmanager.dump
file bookmanager.dump        # expected: "PostgreSQL custom ... dump"

# restore into RDS, using a throwaway postgres:17 container as the client
docker run --rm -i -e PGPASSWORD='<master password>' postgres:17 \
  pg_restore -h app-prod-use1-rds-bookmanager.xxxxxxxxxx.us-east-1.rds.amazonaws.com \
  -U bookadmin -d bookmanager --no-owner < bookmanager.dump
```

**IF YOU HAVE ISSUE** with the above command due to your DB not running, we can still proceed:

```
docker volumes ls

# Should list your your_db_pgdata

# If that works, then run the following, but update 

docker run --rm \
  -v <your-volume-name>:/var/lib/postgresql/data \
  postgres:17 \
  bash -c "pg_ctl -D /var/lib/postgresql/data -l /tmp/pg.log start >/dev/null && pg_dump -U <USERNAME> -d <DATABASE> -Fc" > bookmanager.dump

# Verify the dump succeeded (should say "PostgreSQL custom database dump")
file bookmanager.dump

# Then run the database restore to restore the dump file into your RDS:

docker run --rm -i -e PGPASSWORD='<rds-master-password>' postgres:17 \
  pg_restore -h database-1.cmfosi4ig8ve.us-east-1.rds.amazonaws.com \
  -U bookadmin -d bookmanager --no-owner --clean --if-exists < bookmanager.dump
```


- _Skipping this?_ You can, but your database will have no data or tables. If you have hibernate will automatically create an empty `books` table when the backend restarts. If you don't have hibernate, you'll want to go in and recreate the database:



### Pointing the Backend at RDS

- On your EC2 instance update the database variables to point at RDS:

```bash
SPRING_DATASOURCE_URL=jdbc:postgresql://<rds-endpoint>:5432/bookmanager
SPRING_DATASOURCE_USERNAME=bookadmin
SPRING_DATASOURCE_PASSWORD=<rds-master-password>
```

- Restart the docker container so it picks up the new database:

```bash
docker compose up --build
```

If `docker-compose.yml` still defines a local db service with `depends_on: [db]`, try running `docker compose -f docker-compose.yml up -d --no-deps backend`

### Verifying the Migration

- Open your CloudFront URL (or EC2) in the browser and add a new book (e.g., `"RDS test book"`)
- Confirm the new book shows up in RDS from your EC2 terminal:

```bash
psql -h <rds-endpoint> -U bookadmin -d bookmanager \
  -c "SELECT id, title FROM books;"
```

- Confirm it is **not** in your old local PostgreSQL (`count` should be `0`):

```bash
psql -h localhost -U bookuser -d bookmanager \
  -c "SELECT count(*) FROM books WHERE title = 'RDS test book';"
```

- Keep local PostgreSQL stopped/untouched until Secrets Manager (the next step) is verified, then you can safely disable it.

## Migrating to Secrets Manager

Instead of hardcoding database passwords or API keys inside `.env` files on your EC2 disk, we consolidate our application secrets inside an isolated **AWS Secrets Manager** vault.

Remember the IAM Role (`app-prod-use1-iam-role-secrets-reader`) you attached to your EC2 instance earlier? Because that role grants `secretsmanager:GetSecretValue` on `arn:aws:secretsmanager:*:*:secret:app/production/*`, your EC2 instance can pull temporary credentials from the Instance Metadata Service (IMDS) and fetch your secrets at runtime—zero AWS access keys stored on disk!

Your application code never changes. Docker Compose still reads environment variables from `.env`; we just use a small fetch script to populate `.env` straight from AWS Secrets Manager.

### Step 1: Provision the Secret in AWS

- Open **Secrets Manager => Store a new secret**
- **Secret type:** Select **Other type of secret**
- **Key/value pairs** (or switch to the **Plaintext** tab and paste the JSON below):
  - `DB_USERNAME` → `bookadmin` _(or your RDS master username)_
  - `DB_PASSWORD` → `<your-rds-master-password>`
  - `DB_HOST` → `<your-rds-endpoint>` _(for example: `database-1.cmfosi4ig8ve.us-east-1.rds.amazonaws.com`)_
  - `DB_PORT` → `5432`
  - `DB_NAME` → `bookmanager` _(or your team's database name)_
  - `GOOGLE_BOOKS_API_KEY` → `<your-google-books-api-key>` _(or your team's external API keys / `JWT_SHARED_SECRET`)_

_(Plaintext JSON equivalent)_:

```json
{
  "DB_USERNAME": "bookadmin",
  "DB_PASSWORD": "<your-rds-master-password>",
  "DB_HOST": "<your-rds-endpoint>",
  "DB_PORT": "5432",
  "DB_NAME": "bookmanager",
  "GOOGLE_BOOKS_API_KEY": "<your-google-books-api-key>"
}
```

- Click **Next**
- **Secret name:** `matrix/production/credentials` _(must start with `matrix/production/` so your IAM role's wildcard policy allows access)_
- Leave automatic rotation disabled, click **Next**, then **Store**

### Step 2: Install `awscli` and `jq` on Ubuntu EC2

Our initial EC2 setup script installed Docker, Java, and Maven, so we need two lightweight CLI tools on the host to fetch and parse the secret JSON:

- SSH into your Ubuntu EC2 instance (`ssh -i "<your-key>.pem" ubuntu@<ec2-public-dns>`) and run:

```bash
sudo apt-get update && sudo apt-get install -y awscli jq
```

- Verify your EC2 IAM role is active (no `aws configure` needed!):

```bash
aws sts get-caller-identity
# Expected: returns your Account ID and "assumed-role/app-prod-use1-iam-role-secrets-reader/i-..."
```

### Step 3: Create the Secret-Fetch Script

Because Docker Compose doesn't read Secrets Manager natively on its own, create a host-side script in your project directory that pulls the vault values and writes a locked-down `.env` file (`chmod 600`) for Compose to inject.

- `cd` into your project folder (where `docker-compose.yml` lives) and create `fetch-secrets.sh`:

```bash
cat > fetch-secrets.sh <<'EOF'
#!/bin/bash
set -euo pipefail

SECRET_ID="app/production/credentials"
REGION="us-east-1"

# Fetch secret JSON using the EC2 Instance Profile
SECRET_JSON=$(aws secretsmanager get-secret-value \
  --region "$REGION" \
  --secret-id "$SECRET_ID" \
  --query SecretString \
  --output text)

DB_USER=$(jq -r '.DB_USERNAME' <<< "$SECRET_JSON")
DB_PASS=$(jq -r '.DB_PASSWORD' <<< "$SECRET_JSON")
DB_HOST=$(jq -r '.DB_HOST' <<< "$SECRET_JSON")
DB_PORT=$(jq -r '.DB_PORT' <<< "$SECRET_JSON")
DB_NAME=$(jq -r '.DB_NAME' <<< "$SECRET_JSON")
GB_KEY=$(jq -r '.GOOGLE_BOOKS_API_KEY // empty' <<< "$SECRET_JSON")

# Write .env readable only by ubuntu (chmod 600)
umask 077
cat > .env <<ENV
SPRING_DATASOURCE_URL=jdbc:postgresql://${DB_HOST}:${DB_PORT}/${DB_NAME}
SPRING_DATASOURCE_USERNAME=${DB_USER}
SPRING_DATASOURCE_PASSWORD=${DB_PASS}
GOOGLE_BOOKS_API_KEY=${GB_KEY}
ENV
chmod 600 .env
echo "Secrets fetched and .env updated."
EOF

chmod 700 fetch-secrets.sh
```

### Step 4: Fetch Secrets and Restart Docker Compose

- Run the fetch script and recreate your backend container so it loads the new `.env` values:

```bash
./fetch-secrets.sh
docker compose -f docker-compose.yml up -d --no-deps backend
```

_(Note: Whenever you rotate a password or update a value in AWS Secrets Manager, just re-run `./fetch-secrets.sh && docker compose -f docker-compose.yml up -d --no-deps backend` — zero manual file editing!)_

### Verification Checklist

- **Confirm `.env` populated from AWS:** Run `cat .env` on your EC2 instance and verify `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD`, and `GOOGLE_BOOKS_API_KEY` match your Secrets Manager values.
- **Confirm the container received them:** Run `docker compose logs --tail=30 backend` and verify Spring Boot started cleanly with zero database authentication or connection errors.
- **Confirm end-to-end traffic:** Open your CloudFront URL (`https://<your-cloudfront-domain>.cloudfront.net/`), add or search for a book, and verify the backend reads/writes to RDS normally.
- **Retire local Postgres (if still running):** Stop and remove any leftover local `db` container (`docker compose stop db && docker compose rm -f db`) so your app relies 100% on RDS.



## Setting Up Amazon ECR (Container Registry)

Right now, when we build Docker images on our laptop or on our EC2 instance, those images only exist on that machine's local hard drive. If we want to deploy containers to **Amazon ECS**, scale across multiple servers, or automate deployments with CI/CD, AWS needs a central place to pull our images from.

**Amazon ECR (Elastic Container Registry)** is AWS's fully managed, private Docker image registry—think of it as **Docker Hub inside your own AWS account**, locked down with IAM permissions so only your users and AWS services can push or pull your code.

> **Naming convention:** `[your-name]-[team-name]-ecr-[identifier]`. Keep everything lowercase with hyphens.

### Step 1: Create Your ECR Repositories

You need **one repository per container image** (for example, one for your Spring Boot backend and one for your Angular frontend, if you aren't hosting the UI on S3).

- Open the **Amazon ECR Console => Repositories => Create repository**
- **Visibility settings:** Keep **Private** selected
- **Repository name:** `<your-name>-<team-name>-ecr-backend` *(example: `ash-bigdawg-ecr-backend`)*
- Leave the remaining settings at their defaults and click **Create repository**
- *(Optional)* Repeat the steps above to create `<your-name>-<team-name>-ecr-frontend` if you are containerizing your frontend for ECS
- Click into your newly created repository and copy the **URI** at the top—it follows this format:

```text
<aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/<your-name>-<team-name>-ecr-backend
```

### Step 2: Authenticate Docker to ECR

Unlike Docker Hub, ECR does not use a static password. Instead, the AWS CLI asks IAM for a temporary authorization token (valid for 12 hours) and pipes it straight into `docker login`.

From the machine where you build your images (your laptop or EC2 instance), run:

```bash
aws ecr get-login-password --region us-east-1   | docker login --username AWS --password-stdin <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com
```

*(Expected output: `Login Succeeded`)*

> **💡 MacBook (Apple Silicon M1/M2/M3/M4/M5/M6/MX) Warning:**
> If you build Docker images on an ARM Mac, Docker builds `linux/arm64` images by default. Standard AWS ECS Fargate tasks and `m6i` EC2 instances run on `x86_64` (`linux/amd64`)—pushing an ARM image will cause your container to crash immediately with `exec format error`. Always include `--platform linux/amd64` when building on a Mac!

### Step 3: Build, Tag, and Push Your Image

Docker uses the image's **tag** to know *which* registry to upload to when you run `docker push`.

1. **Navigate to your backend folder** (where your `Dockerfile` lives (look for the dockerfile not the `docker-compose.yml`):

```bash
cd app   # or cd backend for Team NFA
```

2. **Build the image** with your full ECR repository URI as the tag:

```bash
docker build --platform linux/amd64   -t <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/<your-name>-<team-name>-ecr-backend:latest .
```

3. **Push the image to AWS ECR:**

```bash
docker push <aws-account-id>.dkr.ecr.us-east-1.amazonaws.com/<your-name>-<team-name>-ecr-backend:latest
```

*(Optional: If you also created a frontend repository, run the same `docker build` and `docker push` commands from your `book-manager-ui` / `frontend` folder using your `-ecr-frontend` URI.)*

### Verification Checklist

- **Check the ECR Console:** Open **Amazon ECR => Repositories => `<your-name>-<team-name>-ecr-backend`** and check that an image tagged `latest` appears with its digest (`sha256:...`) and push timestamp.
- 
- **Test pulling the image:** On your EC2 instance (or another machine authenticated to ECR), run `docker pull <ecr-repo-uri>:latest` to confirm AWS serves the image.
