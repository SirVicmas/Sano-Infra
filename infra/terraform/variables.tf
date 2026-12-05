variable "aws_region" {
  description = "AWS region for Sano infrastructure."
  type        = string
}

variable "project_name" {
  description = "Name of the project."
  type        = string
}

variable "vpc_cidr" {
  description = "IP address range for the Sano VPC."
  type        = string
}

variable "subnet_cidr" {
  description = "IP address range for the Sano public subnet."
  type        = string
}

variable "availability_zone" {
  description = "Availability Zone for the Sano subnet."
  type        = string
}

variable "ssh_allowed_cidr" {
  description = "Public IP range allowed to access the Sano server through SSH."
  type        = string
}

variable "ami_id" {
  description = "Ubuntu AMI ID for the Sano EC2 instance."
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type for the Sano web server."
  type        = string
}

variable "key_name" {
  description = "Existing EC2 key pair name."
  type        = string
}
