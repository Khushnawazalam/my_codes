variable "instance_type" {
  description = "Type of EC2 instance"
  type        = string
  default     = "t2.micro"
}

variable "ami_id" {
  description = "AMI ID for the EC2 instance"
  type        = string
}

variable "aws_access_key" {
  description = "AWS Access Key ID"
  type        = string
  sensitive   = true
}

variable "aws_secret_key" {
  description = "AWS Secret Access Key"
  type        = string
  sensitive   = true
}

# variable "key_name" {
#   description = "Name of the existing EC2 key pair"
#   type        = string
# }
variable "instance_names" {
  type    = list(string)
  default = ["web-server", "app-server"]
}