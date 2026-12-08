# Task 1 – Documentation (5 hrs 45 mins)
I created Sano, a Clinic Appointment Tracker, using Python, Flask and SQLite. I chose SQLite over PostgreSQL because I wanted to keep the initial setup simple and focus on building the application first. SQLite stores data in a local file and does not require a separate database server. I planned to introduce PostgreSQL in Task 2 when I added Docker.
I set up the GitHub repository and organized the project into separate folders for the frontend, backend, migrations, scripts and tests. I also created a Python virtual environment to keep the project's dependencies separate from other projects.
For dependency management, I used requirements.in to list the packages the project needed. I then used pip-tools to generate requirements.txt with fixed package versions and hashes. This helps make installations consistent and allows package integrity to be checked.
For the application, I used the Flask application factory pattern and SQLAlchemy to define the Patient and Appointment models. I also used Flask-Migrate to manage database migrations. Finally, I committed my changes and pushed them to GitHub.

## Project structure and how the components connect
Sano/
│
├── frontend/
│   └── HTML, CSS, JavaScript and Jinja2
│
├── backend/
│   ├── Flask application
│   ├── Routes
│   ├── Models
│   └── Database configuration
│
├── migrations/
│   └── Database schema changes
│
├── scripts/
│   └── Supporting scripts
│
├── tests/
│   └── Automated tests
│
├── requirements.in
├── requirements.txt
├── .gitignore
└── README.md

## How the components work together:
        User
         |
         v
   Frontend (HTML,
   CSS, JavaScript)
         |
         v
   Flask Backend
         |
         v
     SQLAlchemy
         |
         v
   SQLite Database

 Flask-Migrate
       |
       v
 Database schema
    migrations

 Tests ------> Flask Backend

 Git -------> GitHub Repository

## Challenges
•	I had trouble initializing Flask-Migrate because the application needed a database URL before it could start.
•	I fixed this by providing a temporary SQLite database URL to initialize migrations. I then used an in-memory SQLite database to generate the migration.

## What did I use AI for?
•	I used AI to help me plan the project structure and understand how to set up the Flask application.
•	It helped me understand the Flask application factory, SQLAlchemy models and database migrations.
•	I also used it to understand dependency management with pip-tools and troubleshoot errors during the migration setup.


# Task 2 – Documentation (3 hrs 10 mins)
I containerised Sano using Docker and Docker Compose. I created separate containers for the Flask application and PostgreSQL database. I used Python 3.12-slim as the application image and Gunicorn to run Flask inside the container.
I configured Docker Compose to connect the two containers through an internal network. The application connects to PostgreSQL using the database service name, db. I also added a named volume to preserve database records when containers are recreated. The database port was not exposed to the host.
I added a health check for PostgreSQL so that the application would wait for the database to become healthy before starting. I also added a non-root app user to the application container to improve security. I kept environment variables outside the image and provided an .env.example file to show the required configuration.
I tested the setup by building and starting the containers. PostgreSQL became healthy, the Flask application started successfully, and I confirmed that the application worked and existing records remained available.

## Challenges
•	Docker was not available in my Ubuntu WSL environment. I used Docker Desktop with WSL integration instead of installing another Docker version inside Ubuntu.
•	I also had to configure the application and database containers to communicate correctly and ensure the application waited for PostgreSQL to become healthy.

## What did I use AI for?
•	To understand how the application and database containers communicate.
•	How to configure the PostgreSQL health check, persistent volume and environment variables.

# Task 3 – Documentation (50 mins)
I used AWS in the eu-west-1 (Ireland) region to deploy an Ubuntu virtual machine and host the Sano landing page.
I created a dedicated VPC named sano-vpc with the CIDR range 10.20.0.0/16. Inside it, I created a public subnet with the range 10.20.1.0/24. I attached an Internet Gateway and configured a route table with a default route to the gateway. This allowed resources in the public subnet to communicate with the internet.
Then created a security group named sano-web-sg. It allows HTTP traffic on port 80 from the internet and SSH traffic on port 22 only from my current public IP. I did not expose SSH to the whole internet. I left UFW inactive because the AWS security group controlled inbound access, and incorrect UFW rules could block SSH.
I launched an EC2 instance named sano-web-1 using Ubuntu Server 24.04, with a t3.micro instance type and 8 GiB of gp3 storage. I used EC2 user data to install and configure Nginx automatically during startup. I checked that cloud-init completed successfully and that Nginx was active.
I allocated an Elastic IP address, 52.213.139.10, and associated it with the EC2 instance. AI helped me understand how Elastic IP allocation works and why a static public IP is useful.
I verified the deployment by opening the public IP address in a browser. The landing page displayed the Sano welcome message, the Clinic Appointment Tracker title and the server status. I also connected to the instance using SSH and confirmed that the login user was ubuntu, the hostname was ip-10-20-1-27, and Nginx was active. The EC2 instance passed both AWS status checks.

## Result
A successfully deployed the EC2 instance, configured the network and security group, installed Nginx using user data, assigned an Elastic IP, and verified both HTTP and SSH access.
The AWS resources were created manually for this task. In Task 5, I planned to use Terraform to manage the existing resources instead of creating a second copy. I kept the resources available for the remaining assessment tasks, with cleanup planned after completion.

## What did I use AI for?
I used AI to help me understand Elastic IP allocation in AWS and how it provides a static public IP address for an EC2 instance.



# Task 4 — Cloud Storage (Amazon S3) (1 hr 30 mins)

Amazon S3 was used to create a private storage bucket, upload a test file, verify its security settings and retrieve the file using the AWS CLI.

## 1. S3 bucket configuration
The bucket was created in the eu-west-1 (Ireland) region.
•	Bucket name: sano-assessment-storage-172680191596-172680191596-eu-west-1-an
•	Bucket type: General purpose
•	Access: Private
•	Object Ownership: Bucket owner enforced
•	ACLs: Disabled
•	Block Public Access: All four settings enabled
•	Encryption: SSE-S3 (AES-256)
•	Versioning: Enabled
These settings keep the bucket private and encrypt stored objects. Disabling ACLs allows access to be managed through bucket-level permissions.

## 2. File upload
A test file named task4/test-file.txt was created with the following content:
Sano assessment S3 upload and retrieval test.
The file was uploaded using the AWS CLI with the object key test-file.txt.

## 3. Object verification
The AWS CLI `head-object` command was used to inspect the uploaded object. The output confirmed:
- Object size: 46 bytes
- Content type: `text/plain`
- Server-side encryption: `AES256`
The bucket configuration was also checked to confirm that public access was blocked and bucket ownership controls were active.

## 4. File retrieval and integrity check
The object was downloaded to task4/downloads/test-file.txt.
The original and downloaded files were compared using:
cmp task4/test-file.txt task4/downloads/test-file.txt
The command returned no output, confirming that both files were identical.

## 5. Decisions and reasoning
•	Private bucket: Public access was not required for this task.
•	Block all public access: Reduces the risk of accidental data exposure.
•	Disable ACLs: Keeps access management at bucket level.
•	SSE-S3 encryption: Provides server-side encryption without additional KMS configuration.
•	Enable versioning: Versioning is enabled on the bucket to retain previous object versions.

## 6. Security considerations
No application secrets or real patient data were uploaded. Only a test file was used.
The task demonstrated successful S3 bucket creation, access control configuration, file upload, object metadata and encryption verification, and file retrieval.

The test file remains in the local repository under task4/ as untracked content. It has not been committed.



## What did I use AI for?
I used AI to help me understand and construct AWS CLI commands for uploading, inspecting and downloading objects from the S3 bucket. I ran the commands and checked the results to verify that the upload, encryption settings and file retrieval worked correctly.

# Task 5 — Infrastructure as Code with Terraform (6 hrs 52 mins)
Status: Completed and verified.
Terraform was used to bring the existing Sano AWS infrastructure under Infrastructure as Code (IaC) management.
Instead of creating duplicate resources, the infrastructure created manually in Task 3 was imported into Terraform state. The resources were then defined in Terraform configuration files.

## 1. Infrastructure managed
The Terraform configuration covered:
•	VPC and subnet.
•	Internet Gateway.
•	Route table, internet route and subnet association.
•	Security group with HTTP and restricted SSH access.
•	Ubuntu EC2 instance.
•	Elastic IP and its association with the EC2 instance.

## 2. Terraform project structure
The configuration was created in infra/terraform/.
File	Purpose
main.tf	Defines AWS infrastructure resources.
variables.tf	Defines configurable input variables.
terraform.tfvars	Supplies project values. Not committed to Git.
providers.tf	Configures the AWS provider.
versions.tf	Defines Terraform and provider version requirements.
backend.tf	Configures remote state storage in S3.
.terraform.lock.hcl	Records the selected provider version and checksums.

## 3. Remote state configuration
Terraform state was configured to use the existing private S3 bucket from Task 4.
The state file uses the key task5/terraform.tfstate. S3 lock-file support was enabled with use_lockfile = true to help prevent concurrent Terraform operations from modifying the state.

## 4. Validation and troubleshooting
The following commands were used:
•	terraform fmt to format the configuration.
•	terraform validate to check the configuration.
•	terraform plan to compare the configuration with the existing AWS infrastructure.
During validation, several differences were corrected. These included the EC2 public IP association setting, Elastic IP association, EC2 user data, an unnecessary security group tag change and the import syntax for the route table association.
These corrections helped prevent Terraform from proposing unnecessary changes or resource replacement.

## 5. Final verification
The final Terraform plan returned:
No changes. Your infrastructure matches the configuration.
This confirmed that the existing AWS infrastructure matched the Terraform configuration. No terraform apply was necessary because the resources already existed and were correctly represented.
7. What did I use AI for?
AI assisted with Terraform configuration guidance, resource import troubleshooting, interpreting Terraform plan differences, identifying changes that could cause resource replacement, and Git staging, commit and push guidance.
The proposed changes were reviewed before execution. The commands were run, the results checked, and the final commit pushed to GitHub.

# Task 6 – Documentation (8 hrs 20 mins)


GitHub Actions was used to automate testing, building and deployment of the Sano application to the existing AWS EC2 instance created in Task 3.

## 1. CI/CD workflow
The workflow runs when changes are pushed to the main branch.
The pipeline performs these steps:
1.	Runs the automated tests.
2.	Builds the Docker image.
3.	Packages the deployment artifact.
4.	Uploads the artifact to a private S3 location.
5.	Uses AWS Systems Manager (SSM) to run deployment commands on the EC2 instance.
6.	Applies PostgreSQL database migrations.
7.	Deploys the Flask application and checks the application endpoints.
The deployment depends on the test stage passing. This prevents a failed test run from proceeding to deployment.

## 2. AWS integration and security
GitHub Actions uses OpenID Connect (OIDC) to obtain temporary AWS credentials through an IAM role. This avoids storing long-lived AWS access keys as GitHub secrets.
The IAM role is named sano-github-actions. Its trust policy is restricted to the SirVicmas/Sano-Infra repository and the main branch.
Its S3 upload permissions are limited to the Task 6 artifact location:
task6/artifacts/*
The existing EC2 instance uses an instance profile named sano-ec2. This allows the instance to assume its IAM role and retrieve deployment artifacts from S3. Its S3 access is read-only and limited to the Task 6 artifact location.
AWS Systems Manager is used to execute deployment commands on the EC2 instance instead of using SSH from the GitHub Actions runner.

## 3. Application deployment
The pipeline deploys to the existing production EC2 instance. It uses Docker Compose to manage the application and PostgreSQL containers.
The deployment process includes database migrations before the application is checked. The /patients and /appointments endpoints are checked to verify that the application is responding.

## 4. Testing and verification
A dedicated PostgreSQL test database named sano_test was configured for automated tests. This keeps test operations separate from the production database.
The test setup was verified, with all seven tests passing.
The GitHub Actions workflow was then executed. The deployment completed successfully, and the application endpoint checks passed.

## 5. Important Decisions
•	Run tests before deployment: A failed test run must stop the pipeline. This reduces the risk of deploying untested changes.
•	Reuse the existing EC2 instance: The deployment uses the infrastructure already created in Task 3 instead of creating another server.
•	Use GitHub OIDC: Temporary AWS credentials avoid the need for long-lived access keys.
•	Restrict the OIDC trust policy: Only the Sano repository's main branch can assume the deployment role.
•	Limit S3 permissions: GitHub Actions can upload artifacts only to task6/artifacts/*.
•	Use AWS Systems Manager: Deployment commands run through SSM rather than requiring SSH access from GitHub Actions.
•	Use an EC2 instance profile: The server retrieves artifacts using its own IAM role, with read-only access to the required S3 path.
•	Use a separate test database: Automated tests use sano_test rather than the production database.
•	Keep the deployment scope focused: NGINX changes and optional failure-path testing were not included in this task. The existing deployment was verified before moving on to monitoring.
A temporary IAM create-and-destroy permission test was also not performed. The decision was to proceed with the actual infrastructure setup and review permission changes later.
The GitHub Actions workflow successfully tested, built and deployed Sano to the existing EC2 instance. The application endpoint checks passed.
The final deployment work was committed and pushed to GitHub.
Commit: ddab1cf ci: automate Sano EC2 deployment
7. AI contribution
AI assisted with:
•	Understanding the GitHub Actions workflow.
•	Configuring the test and Docker build stages.
•	Understanding GitHub OIDC and AWS IAM permissions.
•	Setting up the EC2 instance role and SSM deployment process.
•	Troubleshooting deployment and database migration steps.
•	Reviewing command output and deployment verification results.



Task 7 — Monitoring and Alerting (5 hrs 20 mins)
I set up Prometheus and Grafana to monitor the Sano EC2 server. I also used Node Exporter to provide host-level metrics.

## 1. Monitoring setup
I used Docker Compose to run the monitoring services. The setup includes:
•	Prometheus: Collects and stores monitoring metrics.
•	Grafana: Displays metrics in dashboards.
•	Node Exporter: Collects host-level metrics, such as CPU, memory and disk usage.
Prometheus uses a scrape and evaluation interval of 30 seconds. Metric data is retained for three days.
I configured Grafana with a Prometheus data source and created a dashboard to display CPU, memory, disk and server availability.

## 2. Resource limits
The EC2 instance has approximately 909 MiB of available memory. I set Docker memory limits to help control the resources used by the monitoring services.
Service	Memory limit
Prometheus	192 MiB
Grafana	192 MiB
Node Exporter	128 MiB
These limits are maximum usage limits, not reserved memory. Actual memory use must still be monitored to avoid putting too much pressure on the server.
I chose Prometheus and Grafana because I wanted to learn how to use these tools.

## 3. Alert rules
I configured three alert rules in Prometheus:
Alert	Condition	Duration	Severity
HostUnavailable	up{job="sano-ec2"} == 0	2 minutes	Critical
HighMemoryUsage	Memory usage above 85%	5 minutes	Warning
HighCPUUsage	CPU usage above 85%	5 minutes	Warning
The duration settings help prevent short-lived changes from immediately triggering alerts.

## 4. Testing and verification
I verified that Prometheus and Node Exporter were healthy. I also tested the Grafana Prometheus data source successfully.
To test the CPU alert, I used stress-ng to create CPU load on the EC2 instance. The CPU usage went above the 85% threshold, and the HighCPUUsage alert changed through these states:
•	Inactive
•	Pending
•	Firing
The application became unresponsive during the load test. I stopped the test and checked that the stress-ng process had ended. I then checked the monitoring containers and confirmed that they were running. The CPU alert returned to the inactive state.





I did not deliberately trigger the high-memory or host-unavailable alerts.

## 5. Incident response procedure
When an alert appears in Prometheus, I first check the type of alert.
For a CPU alert, I check current CPU usage and determine whether the issue is temporary or continues. I also confirm whether the application is responding.
The investigation can include checking running processes, Docker container resource usage, application logs, memory usage and system load.
If the problem continues, I investigate the cause before taking corrective action. After the issue is resolved, I check that the application is responding and that the alert has returned to its normal state.

## 6. Decisions and limitations
•	Prometheus and Grafana: I chose these tools because I wanted to learn them during this temporary project.
•	Resource limits: I approved memory limits of 192 MiB for Prometheus, 192 MiB for Grafana and 128 MiB for Node Exporter to control resource use on the EC2 instance.
•	Scrape interval and retention: I used a 30-second interval and three-day retention period for this project.
•	Alert thresholds: I used an 85% threshold for CPU and memory alerts.
•	Alertmanager: I did not configure Alertmanager. Alerts are visible in Prometheus, but external email or Slack notifications are not configured.

## 7. Final result
Prometheus collected host metrics, Grafana displayed them in a dashboard, and the CPU alert was successfully tested under load.
The monitoring setup was committed and pushed to GitHub.
Commit: 829bf2d feat: add host resource usage alerts

# Task 7

## Sano Incident Response Procedure(Explained)

## Incident Detection
I use Prometheus and Grafana to monitor the Sano server and its resources. Prometheus collects metrics from the EC2 instance through Node Exporter and checks them against the configured alert rules. Grafana provides dashboards that help me view CPU usage, memory usage, disk usage and server availability.
When an alert appears in Prometheus, I first check what type of alert it is. This helps me understand what might be wrong and decide what I need to investigate first.
For instance, a HighCPUUsage alert means that CPU usage has remained above 85% for five minutes. I treat this as a possible incident and investigate whether the application or server is affected.

## Incident Investigation
My first step is to check whether the problem is temporary or continues over time. I also confirm whether the Sano application is responding.
I use the following commands to investigate the server:
•	top - to view running processes and identify those using the most CPU.
•	uptime - to check the system load average.
•	free -h -  to check available memory.
•	sudo docker stats --no-stream - to check CPU and memory usage for each container.
•	sudo docker logs --tail 100 sano-web-1 - to check recent application logs for errors.
I also check the Prometheus dashboard and alert details to understand how long the issue has been present.
If the web container is using unusually high CPU, I investigate its logs and running processes before deciding what action to take. I also check the database and monitoring containers to see whether another service is contributing to the problem.

## Incident Response
Once I have identified the likely cause, I take steps to reduce the impact on the application. For a high CPU incident, I first check whether the load is caused by an expected activity or an abnormal process. If a test or unnecessary process is causing the load, I stop that process.
If the problem is related to the application, I review the logs and investigate the cause before making changes. I avoid restarting containers without first checking their status and understanding the possible impact.
If a restart is necessary, I restart only the affected service and then check that it starts correctly.
I also monitor available memory and disk space during the investigation to avoid creating another problem while resolving the first one.

## Service Recovery and Verification
After taking action, I check whether CPU usage has returned to a normal level and whether the application is responding again.
I use the following checks:
•	Check CPU and memory usage with top and free -h.
•	Check container status with sudo docker ps.
•	Check container resource usage with sudo docker stats --no-stream
•	Check application logs for new errors.
•	Open the Sano application and confirm that its endpoints respond.
•	Check Prometheus to confirm that the alert has returned to the Inactive state.

I do not consider an incident resolved only because the alert has cleared. I also confirm that the application and its supporting services are healthy.

## Incident Recording and Lessons Learned
After resolving an incident, I record what happened, when it happened, which alert detected it, and what actions I took.
I also record the likely cause, the impact on the application, and how I confirmed that the service recovered. This information helps me understand recurring problems and improve the monitoring setup. If necessary, I can adjust alert thresholds or improve the application to reduce the chance of the same problem happening again.

## Monitoring and Alerting Limitations
The current monitoring setup includes three Prometheus alert rules:
•	HostUnavailable - detects when Prometheus cannot scrape the Node Exporter target for two minutes.
•	HighMemoryUsage - detects when memory usage remains above 85% for five minutes.
•	HighCPUUsage - detects when CPU usage remains above 85% for five minutes.
I tested the CPU alert by generating controlled CPU load with stress-ng. The alert moved from Inactive to Pending and then Firing. After I stopped the test, CPU usage reduced and the alert returned to Inactive.
The memory and host availability alerts were confirmed to be Inactive during the final verification. They were not tested by deliberately creating memory pressure or taking down the monitoring target.
