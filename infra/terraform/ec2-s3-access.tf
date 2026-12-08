# Allow EC2 instances to assume this role.
resource "aws_iam_role" "sano_ec2" {
  name = "sano-ec2"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Principal = {
          Service = "ec2.amazonaws.com"
        }

        Action = "sts:AssumeRole"
      }
    ]
  })
}

# Create an instance profile for the EC2 role.
resource "aws_iam_instance_profile" "sano_ec2" {
  name = "sano-ec2"
  role = aws_iam_role.sano_ec2.name
}

# Allow EC2 to download Task 6 Docker artifacts only.
resource "aws_iam_role_policy" "sano_ec2_s3" {
  name = "sano-ec2-s3-download"
  role = aws_iam_role.sano_ec2.id

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [
      {
        Effect = "Allow"

        Action = [
          "s3:GetObject"
        ]

        Resource = "arn:aws:s3:::sano-assessment-storage-172680191596-172680191596-eu-west-1-an/task6/artifacts/*"
      }
    ]
  })
}

# Allow EC2 to register with Systems Manager and receive Run Command.
resource "aws_iam_role_policy_attachment" "sano_ec2_ssm" {
  role       = aws_iam_role.sano_ec2.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}