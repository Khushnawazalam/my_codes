variable "aws_region" {
  type        = string
  description = "AWS region to deploy resources"
  default     = "ap-south-1"
}

variable "ami_id" {
  type        = string
  description = "AMI ID for the EC2 instance"
}

variable "instance_type" {
  type        = string
  description = "EC2 instance type"
  default     = "t2.micro"
}

variable "instance_name" {
  description = "testing tf"
  type        = string
}
variable "access_key" {
  description = "aws access key"
  type        = string
}

variable "secret_key_key" {
  description = "aws secret_key"
  type        = string
}
