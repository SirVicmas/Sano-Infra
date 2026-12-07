# Reference the existing GitHub OIDC provider.
data "aws_iam_openid_connect_provider" "github_actions" {
  url = "https://token.actions.githubusercontent.com"
}

# Create an IAM role for GitHub Actions.
resource "aws_iam_role" "github_actions" {
  name = "sano-github-actions"

  # Allow only the Sano repository's main branch to assume this role.
  assume_role_policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Principal = {
          Federated = data.aws_iam_openid_connect_provider.github_actions.arn
        }

        Action = "sts:AssumeRoleWithWebIdentity"

        Condition = {
          StringEquals = {
            "token.actions.githubusercontent.com:aud" = "sts.amazonaws.com"
            "token.actions.githubusercontent.com:sub" = "repo:SirVicmas@105070133/Sano-Infra@1482059685:ref:refs/heads/main"
          }
        }
      }
    ]
  })
}

# Allow uploads to the Sano Task 6 artifact folder only.
resource "aws_iam_role_policy" "github_actions_s3" {
  name = "sano-github-actions-s3-upload"
  role = aws_iam_role.github_actions.id

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Action = [
          "s3:PutObject",
          "s3:AbortMultipartUpload",
          "s3:ListMultipartUploadParts"
        ]

        Resource = "arn:aws:s3:::sano-assessment-storage-172680191596-172680191596-eu-west-1-an/task6/artifacts/*"
      }
    ]
  })
}