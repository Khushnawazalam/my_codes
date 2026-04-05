variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "ami_id" {
  description = "AMI ID for EC2 instance"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t2.micro"
}

variable "instance_name" {
  description = "Vikash-server"
  type        = string
}

variable "access_key" {
  description = "aws access key"
  type        = string
}
variable "secret_key" {
  description = "aws secret_key"
  type        = string
}