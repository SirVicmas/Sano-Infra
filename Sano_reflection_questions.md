# Sano Reflection Questions

## Q3. One example where AI improved my work

A good example is the Terraform work in Task 5. I had initially planned to create the AWS resources again using Terraform. AI suggested that I import the resources that already existed from Task 3 instead.

It showed me how to use the `terraform import` command. The command follows this format:

```bash
terraform import <terraform_resource_address> <aws_resource_id>
```

For example, to import an existing VPC:

```bash
terraform import aws_vpc.sano_vpc vpc-xxxxxxxxxxxxxxxxx
```

This helped me understand how Terraform can take control of existing infrastructure without creating it again. I then used `terraform plan` to compare my configuration with the actual AWS resources and correct any differences.

This approach saved time and helped me avoid duplicate resources or unnecessary changes to the existing infrastructure.

## Q5. Two decisions I made without AI

### 1. Using SQLite for the initial application setup in Task 1

I chose SQLite because I wanted to focus on getting the Flask application working before adding more infrastructure. SQLite was simple to set up and did not require a separate database server or additional credentials. I knew I could introduce PostgreSQL later when the project needed a more complete database setup. This helped me avoid adding complexity too early.

### 2. Using GitHub OIDC for AWS authentication in Task 6

I chose GitHub OIDC instead of storing long-lived AWS access keys as GitHub secrets. With OIDC, GitHub Actions can request temporary AWS credentials when the workflow runs. This means I do not need to store permanent AWS credentials in the repository settings or manage their rotation in the same way.

I also wanted to limit which workflows could access AWS. The IAM trust policy was restricted to my `SirVicmas/Sano-Infra` repository and its `main` branch. I trusted this approach because it reduced the need to manage long-lived credentials and limited access to the intended repository and branch.

## Q6. One area I would struggle to defend

One possible area is the GitHub Actions and AWS IAM integration, particularly the OIDC trust policy, IAM permissions and EC2 instance role.

These configurations involve several AWS security concepts. Although I reviewed and tested the setup, I may struggle to explain every policy condition and permission in detail without referring to documentation.

## Q4. An AI output that was wrong, incomplete or subtly unsafe

One example came up during Task 6 when I was setting up AWS permissions for GitHub Actions. AI suggested testing the IAM role by temporarily giving it permission to create and delete AWS resources. This raised a concern because those permissions were broader than what the deployment workflow needed.

I questioned whether that level of access was necessary. The workflow only needed to upload deployment artifacts to S3 and carry out the deployment. I decided not to perform the temporary permission test and continued with the actual infrastructure setup.
