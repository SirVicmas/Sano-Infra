# Create the dedicated Sano VPC.
resource "aws_vpc" "sano" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = false

  tags = {
    Name = "${var.project_name}-vpc"
  }
}

# Create the Sano subnet.
resource "aws_subnet" "sano_public" {
  vpc_id                  = aws_vpc.sano.id
  cidr_block              = var.subnet_cidr
  availability_zone       = var.availability_zone
  map_public_ip_on_launch = false

  tags = {
    Name = "\t${var.project_name}-public-subnet-1a"
  }
}

# Attach an Internet Gateway to the Sano VPC.
resource "aws_internet_gateway" "sano" {
  vpc_id = aws_vpc.sano.id

  tags = {
    Name = "${var.project_name}-igw"
  }
}

# Create the Sano public route table.
resource "aws_route_table" "sano_public" {
  vpc_id = aws_vpc.sano.id

  tags = {
    Name = "${var.project_name}-public-rt"
  }
}

# Route internet-bound traffic through the Internet Gateway.
resource "aws_route" "sano_internet" {
  route_table_id         = aws_route_table.sano_public.id
  destination_cidr_block = "0.0.0.0/0"
  gateway_id             = aws_internet_gateway.sano.id
}

# Associate the route table with the Sano subnet.
resource "aws_route_table_association" "sano_public" {
  subnet_id      = aws_subnet.sano_public.id
  route_table_id = aws_route_table.sano_public.id
}

# Create the Sano web security group.
resource "aws_security_group" "sano_web" {
  name        = "${var.project_name}-web-sg"
  description = "Security group for Sano web server"
  vpc_id      = aws_vpc.sano.id

  # Allow HTTP traffic from the internet.
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Allow SSH only from the approved public IP.
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.ssh_allowed_cidr]
  }

  # Allow outbound traffic.
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}


# Manage the existing Sano web server.
resource "aws_instance" "sano_web" {
  iam_instance_profile        = aws_iam_instance_profile.sano_ec2.name
  ami                         = var.ami_id
  instance_type               = var.instance_type
  key_name                    = var.key_name
  subnet_id                   = aws_subnet.sano_public.id
  vpc_security_group_ids      = [aws_security_group.sano_web.id]
  associate_public_ip_address = true

  # Preserve the existing cloud-init script.
  user_data = chomp(<<-CLOUDINIT
    #!/bin/bash
    set -eux

    apt-get update
    apt-get install -y nginx

    cat > /var/www/html/index.html <<'EOF'
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sano | Clinic Appointment Tracker</title>
    </head>
    <body>
        <h1>Welcome to Sano</h1>
        <p>Clinic Appointment Tracker</p>
        <p>Server status: Running</p>
    </body>
    </html>
    EOF

    systemctl enable nginx
    systemctl start nginx
  CLOUDINIT
  )
  # Preserve the existing instance security settings.
  monitoring        = false
  ebs_optimized     = true
  source_dest_check = true

  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = "required"
    http_put_response_hop_limit = 2
    instance_metadata_tags      = "disabled"
  }

  root_block_device {
    volume_size           = 8
    volume_type           = "gp3"
    iops                  = 3000
    throughput            = 125
    encrypted             = false
    delete_on_termination = true
  }

  tags = {
    Name = "${var.project_name}-web-1"
  }
}


# Manage the existing Sano Elastic IP.
resource "aws_eip" "sano_web" {
  domain = "vpc"
}

# Manage the existing Elastic IP association.
resource "aws_eip_association" "sano_web" {
  allocation_id = aws_eip.sano_web.id
  instance_id   = aws_instance.sano_web.id
}

